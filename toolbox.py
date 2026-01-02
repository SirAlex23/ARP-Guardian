import scapy.all as scapy
import time

def obtener_mac(ip):
    """
    Envía una solicitud ARP a una IP y devuelve su dirección MAC física.
    """
    # 1. Crear solicitud ARP (¿Quién tiene la IP X?)
    peticion_arp = scapy.ARP(pdst=ip)
    
    # 2. Crear trama Ethernet (Broadcast: enviarlo a todos)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    
    # 3. Unir ambas partes
    paquete_final = broadcast/peticion_arp
    
    # 4. Enviar y recibir respuesta (srp = send and receive packet)
    # verbose=False para que no llene la terminal de texto
    respuesta = scapy.srp(paquete_final, timeout=2, verbose=False)[0]
    
    # 5. Extraer la MAC de la respuesta
    if respuesta:
        # Devolvemos la MAC del primer dispositivo que respondió
        return respuesta[0][1].hwsrc
    else:
        return None

# Pequeña prueba para ver si funciona (solo se ejecuta si lanzas este archivo)
if __name__ == "__main__":
    ip_objetivo = input("Introduce la IP de tu Router (ej. 192.168.1.1): ")
    mac_resultado = obtener_mac(ip_objetivo)
    print(f"La MAC de {ip_objetivo} es: {mac_resultado}")