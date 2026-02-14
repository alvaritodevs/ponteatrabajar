import cv2
from ultralytics import YOLO
import requests
import time

# ===== ELEVENLABS API CONFIGURATION =====
ELEVENLABS_API_KEY = ""
AGENT_ID = ""
AGENT_PHONE_NUMBER_ID = ""
TO_NUMBER = ""  # TODO: Replace with your destination phone number (E.164 format)

# API endpoint
ELEVENLABS_API_URL = "https://api.elevenlabs.io/v1/convai/twilio/outbound-call"

def make_outbound_call():
    """
    Makes an outbound call using the ElevenLabs API.
    Returns True if successful, False otherwise.
    """
    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }
    
    payload = {
        "agent_id": AGENT_ID,
        "agent_phone_number_id": AGENT_PHONE_NUMBER_ID,
        "to_number": TO_NUMBER
    }
    
    try:
        print(f"\n[API CALL] Initiating outbound call to {TO_NUMBER}...")
        response = requests.post(ELEVENLABS_API_URL, json=payload, headers=headers)
        
        if response.status_code == 200 or response.status_code == 201:
            print(f"[API CALL] ✓ Call initiated successfully!")
            print(f"[API CALL] Response: {response.json()}")
            return True
        else:
            print(f"[API CALL] ✗ Failed to initiate call. Status: {response.status_code}")
            print(f"[API CALL] Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"[API CALL] ✗ Error making API call: {e}")
        return False

def main():
    print("Initializing YOLOv8 model... (this may take a while on first run)")
    # Load the YOLOv8 model (Nano version for speed)
    model = YOLO("yolov8n.pt")
    
    # Initialize video capture with robust fallback
    cap = None
    
    # Try likely camera indices
    for index in [0, 1]:
        # Try different backends
        backends = [cv2.CAP_DSHOW, cv2.CAP_MSMF, cv2.CAP_ANY]
        for backend in backends:
            print(f"Trying camera index {index} with backend {backend}...")
            try:
                temp_cap = cv2.VideoCapture(index, backend)
                if temp_cap.isOpened():
                    # Try to read a frame to confirm it actually works
                    ret, frame = temp_cap.read()
                    if ret:
                        print(f"Successfully opened camera {index} with backend {backend}")
                        cap = temp_cap
                        break
                    else:
                        print(f"Opened camera {index} but failed to read frame.")
                        temp_cap.release()
                else:
                     temp_cap.release()
            except Exception as e:
                print(f"Exception trying camera {index}: {e}")
        
        if cap:
            break

    if cap is None:
        print("Error: Could not open any video device.")
        return

    # Set resolution to a reasonable size for performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("Starting phone detection. Press 'q' to quit.")
    print(f"Will trigger call when phone detected with confidence > 0.5")
    
    # Call tracking - prevents duplicate calls in same detection session
    call_made = False
    last_call_time = 0
    CALL_COOLDOWN = 30  # Minimum seconds between calls

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Run YOLO object detection
        results = model(frame, verbose=False, stream=True)
        
        phone_detected = False
        high_confidence_detection = False
        confidence = 0.0
        
        # Parse results and look for cell phone (class 67)
        for r in results:
            boxes = r.boxes
            for box in boxes:
                # Class 67 is 'cell phone'
                if int(box.cls[0]) == 67 and box.conf[0] > 0.1:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    confidence = float(box.conf[0])
                    phone_detected = True
                    
                    # Check if confidence is high enough for call trigger
                    if confidence > 0.5:
                        high_confidence_detection = True
                    
                    # Draw bounding box around the phone
                    box_color = (0, 255, 255) if high_confidence_detection else (0, 255, 0)
                    cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 2)
                    
                    # Display confidence
                    cv2.putText(frame, f"Phone: {confidence:.2f}", (x1, y1 - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, box_color, 2)
                    break

        # Trigger API call if high confidence detection and no recent call
        current_time = time.time()
        if high_confidence_detection and not call_made:
            if current_time - last_call_time >= CALL_COOLDOWN:
                success = make_outbound_call()
                if success:
                    call_made = True
                    last_call_time = current_time

        # Reset call flag when phone is no longer detected
        if not phone_detected:
            call_made = False

        # Display status
        if phone_detected:
            if high_confidence_detection:
                if call_made:
                    status = "Phone Detected - Call Triggered!"
                    color = (0, 255, 255)  # Yellow
                else:
                    status = f"Phone Detected (High Conf: {confidence:.2f})"
                    color = (0, 255, 255)  # Yellow
            else:
                status = f"Phone Detected (Low Conf: {confidence:.2f})"
                color = (0, 255, 0)  # Green
        else:
            status = "No Phone"
            color = (0, 0, 255)  # Red
        
        cv2.putText(frame, f"Status: {status}", (10, 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        
        # Display call status
        if call_made:
            cv2.putText(frame, "CALL ACTIVE", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        
        cv2.imshow('Phone Detection', frame)

        k = cv2.waitKey(1) & 0xff
        if k == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
