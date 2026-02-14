# 📱 PONTE A TRABAJAR - Detección de Teléfono con Llamada Automática

## 📋 Descripción del Proyecto

Este proyecto utiliza **visión por computadora** (OpenCV + YOLOv8) para detectar teléfonos móviles a través de tu cámara web. Cuando detecta un teléfono con alta confianza (>50%), automáticamente realiza una **llamada telefónica** usando la API de ElevenLabs.

### ¿Qué hace exactamente?

1. **Captura video** de tu cámara web en tiempo real
2. **Detecta teléfonos móviles** usando el modelo YOLOv8
3. **Realiza una llamada automática** cuando detecta un teléfono con confianza >50%
4. **Muestra en pantalla** el estado de detección y las llamadas realizadas

---

## 🛠️ Requisitos Previos

### Software Necesario

- **Python 3.8 o superior** ([Descargar aquí](https://www.python.org/downloads/))
- **Cámara web** funcional conectada a tu ordenador
- **Conexión a Internet** (para descargar el modelo YOLOv8 y realizar llamadas)

### Cuenta de ElevenLabs

Necesitas tener una cuenta activa en [ElevenLabs](https://elevenlabs.io/) con:
- Un **Agent ID** configurado
- Un **Agent Phone Number ID** 
- Tu **API Key**

---

## 📦 Instalación Paso a Paso

### Paso 1: Clonar o Descargar el Proyecto

Si ya tienes la carpeta del proyecto, sáltate este paso. Si no:

```bash
# Navega a la carpeta donde quieres el proyecto
cd C:\Users\usuario\Desktop\Python

# Si lo tienes en Git, clónalo:
git clone <url-del-repositorio>
```

### Paso 2: Abrir Terminal en la Carpeta del Proyecto

1. Abre el **Explorador de Archivos**
2. Navega a: `C:\Users\tito\Desktop\Python\finScrolling`
3. En la barra de direcciones, escribe `cmd` y presiona **Enter**
4. Se abrirá una terminal en esa ubicación

### Paso 3: Crear un Entorno Virtual (Recomendado)

```bash
# Crear entorno virtual
python -m venv venv

# Activar el entorno virtual
venv\Scripts\activate
```

Verás `(venv)` al inicio de tu línea de comandos cuando esté activado.

### Paso 4: Instalar Dependencias

```bash
pip install -r requirements.txt
```

Esto instalará:
- `opencv-python` - Para procesamiento de video
- `numpy` - Para operaciones numéricas
- `ultralytics` - Para el modelo YOLOv8
- `requests` - Para llamadas a la API

**⏱️ Nota:** La primera vez puede tardar varios minutos.

---

## ⚙️ Configuración

### Configurar tus Credenciales de ElevenLabs

Abre el archivo `main.py` con tu editor de texto favorito y modifica las siguientes líneas (están al principio del archivo):

```python
# ===== ELEVENLABS API CONFIGURATION =====
ELEVENLABS_API_KEY = "tu_api_key_aqui"  # ← Cambia esto
AGENT_ID = "tu_agent_id_aqui"  # ← Cambia esto
AGENT_PHONE_NUMBER_ID = "tu_phone_number_id_aqui"  # ← Cambia esto
TO_NUMBER = "+34623199787"  # ← Cambia esto por el número al que quieres llamar
```

#### ¿Dónde encuentro estos datos?

1. **API Key**: En tu dashboard de ElevenLabs → Settings → API Keys
2. **Agent ID**: En ElevenLabs → Conversational AI → Tu agente → ID
3. **Agent Phone Number ID**: En ElevenLabs → Phone Numbers → ID del número
4. **TO_NUMBER**: El número de teléfono destino en formato internacional (ej: `+34612345678`)

> [!WARNING]
> **¡IMPORTANTE!** Nunca compartas tu API Key públicamente. Si subes este código a GitHub, usa variables de entorno o un archivo `.env` (no incluido en este proyecto).

---

## 🚀 Uso del Programa

### Ejecutar la Detección

Con el entorno virtual activado, ejecuta:

```bash
python main.py
```

### ¿Qué verás en pantalla?

1. **Ventana de video** mostrando lo que ve tu cámara
2. **Cuadros de detección** alrededor de los teléfonos detectados:
   - **Verde**: Teléfono detectado con baja confianza (<50%)
   - **Amarillo**: Teléfono detectado con alta confianza (>50%)
3. **Texto de estado** en la esquina superior izquierda:
   - `No Phone` (rojo) - No se detecta ningún teléfono
   - `Phone Detected (Low Conf: X.XX)` (verde) - Teléfono detectado pero sin llamar
   - `Phone Detected (High Conf: X.XX)` (amarillo) - Teléfono detectado, listo para llamar
   - `CALL ACTIVE` - Se ha realizado una llamada

### Funcionamiento de las Llamadas

- **Umbral de confianza**: Solo llama cuando la confianza es **>50%**
- **Cooldown**: Espera **30 segundos** entre llamadas para evitar spam
- **Reset automático**: Cuando el teléfono desaparece de la imagen, se resetea el estado

### Salir del Programa

Presiona la tecla **`q`** mientras la ventana de video está activa.

---

## 🎯 Casos de Uso

### Ejemplo 1: Detección de Uso de Móvil en el Trabajo
Coloca la cámara apuntando a tu área de trabajo. Cuando detecte que estás usando el móvil, recibirás una llamada recordándote que debes trabajar.

### Ejemplo 2: Control Parental
Monitoriza si tus hijos están usando el móvil cuando no deberían (requiere configuración ética y legal apropiada).

### Ejemplo 3: Recordatorio Personal
Úsalo como recordatorio automático cuando detecte que estás usando el teléfono en momentos específicos.

---

## 🔧 Solución de Problemas

### Error: "Could not open any video device"

**Problema**: No se puede acceder a la cámara.

**Soluciones**:
1. Verifica que tu cámara esté conectada y funcionando
2. Cierra otras aplicaciones que puedan estar usando la cámara (Zoom, Teams, etc.)
3. Prueba con otra cámara si tienes varias conectadas
4. En Windows, verifica los permisos de la cámara en: Configuración → Privacidad → Cámara

### Error: "API CALL Failed"

**Problema**: La llamada a ElevenLabs no funciona.

**Soluciones**:
1. Verifica que tu API Key sea correcta
2. Comprueba que tienes créditos en tu cuenta de ElevenLabs
3. Verifica que el Agent ID y Phone Number ID sean correctos
4. Asegúrate de tener conexión a Internet

### El modelo YOLOv8 tarda mucho en cargar

**Solución**: La primera vez que ejecutas el programa, YOLOv8 descarga el modelo (~6MB). Esto es normal y solo ocurre una vez.

### No detecta mi teléfono

**Soluciones**:
1. Asegúrate de que el teléfono esté bien iluminado
2. Acerca el teléfono más a la cámara
3. Prueba con diferentes ángulos
4. El modelo detecta mejor teléfonos en posición vertical

### La ventana de video se congela

**Solución**: Presiona `q` para cerrar y vuelve a ejecutar el programa.

---

## 📊 Parámetros Ajustables

Puedes modificar estos valores en `main.py` para personalizar el comportamiento:

```python
# Línea 96: Tiempo mínimo entre llamadas (en segundos)
CALL_COOLDOWN = 30  # Aumenta para más tiempo entre llamadas

# Línea 115: Confianza mínima para mostrar detección
if int(box.cls[0]) == 67 and box.conf[0] > 0.1:  # Cambia 0.1

# Línea 121: Confianza mínima para realizar llamada
if confidence > 0.5:  # Cambia 0.5 (50% de confianza)

# Líneas 87-88: Resolución de la cámara
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # Ancho
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)  # Alto
```

---

## 🔒 Seguridad y Privacidad

> [!CAUTION]
> **Consideraciones Importantes**:
> - Este programa accede a tu cámara web
> - Realiza llamadas telefónicas automáticas
> - Envía datos a la API de ElevenLabs
> - **NO grabes a personas sin su consentimiento**
> - Cumple con las leyes de privacidad de tu país

### Recomendaciones:

1. **No subas tu API Key a repositorios públicos**
2. **Informa a las personas** si van a ser grabadas
3. **Usa solo en entornos controlados** donde tengas permiso
4. **Revisa los términos de servicio** de ElevenLabs

---

## 📝 Estructura del Proyecto

```
finScrolling/
│
├── main.py                    # Código principal del programa
├── requirements.txt           # Dependencias de Python
├── PONTE_A_TRABAJAR.md       # Este archivo (instrucciones)
│
└── yolov8n.pt                # Modelo YOLOv8 (se descarga automáticamente)
```

---

## 🆘 Soporte y Contacto

Si tienes problemas:

1. **Revisa la sección de Solución de Problemas** arriba
2. **Verifica los logs** en la terminal para mensajes de error
3. **Consulta la documentación oficial**:
   - [OpenCV](https://docs.opencv.org/)
   - [Ultralytics YOLOv8](https://docs.ultralytics.com/)
   - [ElevenLabs API](https://elevenlabs.io/docs)

---

## 📜 Licencia

Este proyecto es de uso personal y educativo. Úsalo responsablemente.

---

## 🎉 ¡Listo para Empezar!

Ahora que has leído las instrucciones:

1. ✅ Instala las dependencias
2. ✅ Configura tus credenciales de ElevenLabs
3. ✅ Ejecuta `python main.py`
4. ✅ ¡Ponte a trabajar! 💪

---

**Última actualización**: Febrero 2026
