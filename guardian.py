import scapy.all as scapy
from toolbox import obtener_mac
from datetime import datetime
import sys

# --- CONFIGURACIÓN ---
IP_ROUTER = "192.168.1.21" 
MAC_REAL_ROUTER = "c8:3d:d4:66:8e:4f" 
LOG_FILE = "registro_seguridad.txt"

def registrar_evento(mensaje):
    """Guarda el evento con fecha y hora en un archivo de texto."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {mensaje}\n")

def procesar_paquete(paquete):
    if paquete.haslayer(scapy.ARP) and paquete[scapy.ARP].op == 2:
        try:
            ip_emisor = paquete[scapy.ARP].psrc
            mac_emisora = paquete[scapy.ARP].hwsrc

            if ip_emisor == IP_ROUTER:
                if mac_emisora != MAC_REAL_ROUTER:
                    alerta = f"🚨 ATAQUE DETECTADO: {ip_emisor} está siendo suplantada por {mac_emisora}"
                    print("\n" + "!"*50 + f"\n{alerta}\n" + "!"*50 + "\n")
                    registrar_evento(alerta)
                else:
                    # Registro silencioso en el log para no llenar la terminal
                    registrar_evento(f"OK: Tráfico verificado desde Router ({ip_emisor})")
                    print(f"[OK] Tráfico verificado ({ip_emisor})", end="\r")

        except Exception as e:
            registrar_evento(f"ERROR: {str(e)}")

print(f"🛡️ ARP-Guardian activo y registrando en '{LOG_FILE}'...")
print("Protegiendo conexión... Presiona Ctrl+C para finalizar.")

# Registro de inicio de sesión
registrar_evento("--- INICIO DE MONITOREO DE RED ---")

try:
    scapy.sniff(store=0, prn=procesar_paquete)
except KeyboardInterrupt:
    registrar_evento("--- MONITOREO FINALIZADO POR USUARIO ---")
    print("\n\nGuardado log de seguridad. Saliendo...")