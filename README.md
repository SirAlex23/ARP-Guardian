# 🛡️ ARP-Guardian: Network Security Monitor

**ARP-Guardian** es una herramienta de ciberseguridad desarrollada en Python diseñada para la **defensa activa** de redes locales. Su función principal es detectar ataques de **ARP Spoofing** (Man-in-the-Middle) en tiempo real, protegiendo la integridad de la conexión entre el usuario y su puerta de enlace (router).

---

## 🎯 Propósito del Proyecto
En una red local, el protocolo ARP es vulnerable por naturaleza. **ARP-Guardian** actúa como un centinela que:
1. **Verifica identidades**: Memoriza la "huella digital" (MAC) real del router.
2. **Detecta engaños**: Identifica paquetes maliciosos que intentan redirigir tu tráfico hacia un atacante.
3. **Audita la red**: Genera un registro histórico de eventos para análisis forense posterior.

## 🚀 Funcionalidades Destacadas
* 🔍 **Escaneo Inteligente**: Herramienta integrada para identificar dispositivos legítimos en la red.
* 🚨 **Alertas en Tiempo Real**: Notificaciones visuales inmediatas si se detecta una suplantación de identidad.
* 📋 **Log de Seguridad**: Registro automático de eventos en `registro_seguridad.txt` con marcas de tiempo precisas.
* 🛡️ **Modo Guardián**: Ejecución en segundo plano con bajo consumo de recursos mediante el motor de Scapy.

## 🛠️ Instalación y Configuración

### 1. Clonar y Preparar el Entorno
```bash
# Clonar el repositorio
git clone [https://github.com/siralex23/ARP-Guardian.git](https://github.com/siralex23/ARP-Guardian.git)
cd ARP-Guardian

# Crear y activar entorno virtual
python -m venv venv
.\venv\Scripts\activate

# Instalar dependencias
pip install scapy colorama

### 2. Uso del sistema
Es imprescindible ejecutar la terminal como administrador para permitir el acceso a nivel de red

**PASO A** 
Obtener la MAC del router:
`python toolbox.py`

PASO B
Iniciar el escudo
`python guardian.py`
