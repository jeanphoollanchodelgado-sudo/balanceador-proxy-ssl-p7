
import time
import urllib.request
import urllib.error
from datetime import datetime

# Direcciones de los servicios que se van a supervisar
SERVICIOS = {
    "Control Radial - Frontend": "http://192.168.1.76:3005/escuchar",
    "HogarPro - Frontend": "http://192.168.1.77:3008/"
}

# Comprueba si un servicio responde correctamente
def verificar_servicio(nombre, url):
    try:
        # Realizar una petición HTTP con tiempo máximo de espera
        with urllib.request.urlopen(url, timeout=5) as respuesta:
            codigo = respuesta.getcode()

            if 200 <= codigo < 400:
                print(f"[ACTIVO] {nombre} - HTTP {codigo}", flush=True)
            else:
                print(f"[ALERTA] {nombre} - HTTP {codigo}", flush=True)

    except urllib.error.HTTPError as error:
        print(f"[ALERTA] {nombre} - HTTP {error.code}", flush=True)

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        print(f"[CAIDO] {nombre} - {error}", flush=True)


# Ejecuta el monitoreo continuamente
def iniciar_monitor():
    print("Monitor de servicios iniciado.", flush=True)

    while True:
        print("\n================================", flush=True)
        print("Fecha:", datetime.now(), flush=True)
        print("Verificando servicios...", flush=True)

        # Revisar todos los servicios registrados
        for nombre, url in SERVICIOS.items():
            verificar_servicio(nombre, url)

        # Esperar 15 segundos antes de la siguiente revisión
        time.sleep(15)


# Punto de entrada del programa
if __name__ == "__main__":
    iniciar_monitor()

