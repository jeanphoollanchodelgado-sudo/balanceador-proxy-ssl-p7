
import time
import urllib.request
import urllib.error
from datetime import datetime

SERVICIOS = {
    "Control Radial - Frontend": "http://192.168.1.76:3005/escuchar",
    "Control Radial - API": "http://192.168.1.76:3001/api/ahora",
    "HogarPro - Frontend": "http://192.168.1.77:3008/"
}


def verificar_servicio(nombre, url):
    try:
        respuesta = urllib.request.urlopen(url, timeout=5)
        codigo = respuesta.getcode()

        if 200 <= codigo < 400:
            print(f"[ACTIVO] {nombre} - HTTP {codigo}", flush=True)
        else:
            print(f"[ALERTA] {nombre} - HTTP {codigo}", flush=True)

    except Exception as error:
        print(f"[CAIDO] {nombre} - {error}", flush=True)


def iniciar_monitor():
    print("Monitor de servicios iniciado.", flush=True)

    while True:
        print("\n================================", flush=True)
        print("Fecha:", datetime.now(), flush=True)
        print("Verificando servicios...", flush=True)

        for nombre, url in SERVICIOS.items():
            verificar_servicio(nombre, url)

        time.sleep(15)


if __name__ == "__main__":
    iniciar_monitor()

