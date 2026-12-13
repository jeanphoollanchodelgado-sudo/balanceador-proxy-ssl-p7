
import time
import urllib.request
import urllib.error
from datetime import datetime

# Servicios que serán supervisados
SERVICIOS = {
    "Control Radial - Frontend": "http://192.168.1.76:3005/escuchar",
    "HogarPro - Frontend": "http://192.168.1.77:3008/"
}

# Estado anterior de cada servicio
estados = {}

# Comprueba la disponibilidad de un servicio
def verificar_servicio(nombre, url):
    try:
        with urllib.request.urlopen(url, timeout=5) as respuesta:
            codigo = respuesta.getcode()

            if 200 <= codigo < 400:
                return True, codigo

            return False, codigo

    except urllib.error.HTTPError as error:
        return False, error.code

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return False, str(error)


# Detecta cambios en el estado de los servicios
def supervisar_servicio(nombre, url):
    activo, resultado = verificar_servicio(nombre, url)

    estado_actual = "ACTIVO" if activo else "CAIDO"
    estado_anterior = estados.get(nombre)

    if estado_anterior is None:
        print(
            f"[INICIAL] {nombre}: {estado_actual} - {resultado}",
            flush=True
        )

    elif estado_anterior != estado_actual:
        if activo:
            print(
                f"[RECUPERADO] {nombre}: vuelve a estar disponible "
                f"- HTTP {resultado}",
                flush=True
            )
        else:
            print(
                f"[FALLO DETECTADO] {nombre}: dejó de responder "
                f"- {resultado}",
                flush=True
            )

    else:
        print(
            f"[{estado_actual}] {nombre} - {resultado}",
            flush=True
        )

    estados[nombre] = estado_actual


# Ejecuta la supervisión continuamente
def iniciar_monitor():
    print("Daemon de supervisión iniciado.", flush=True)

    while True:
        print("\n================================", flush=True)
        print("Fecha:", datetime.now(), flush=True)
        print("Iniciando comprobación de servicios...", flush=True)

        for nombre, url in SERVICIOS.items():
            supervisar_servicio(nombre, url)

        time.sleep(15)


if __name__ == "__main__":
    iniciar_monitor()

