# Balanceador de Carga, Proxy Inverso y SSL – Grupo P7

## 1. Descripción del proyecto

El proyecto implementa un balanceador de carga, un proxy inverso y una conexión HTTPS mediante NGINX en Ubuntu Server 24.04.5 LTS.

Permite centralizar el acceso a dos aplicaciones desarrolladas por los grupos:

- Control Radial (G5).
- HogarPro (G8).

También incorpora un monitor desarrollado en Python para comprobar periódicamente la disponibilidad de los servicios.

## 2. Arquitectura de red

| Componente | Dirección | Puerto |
|---|---|---|
| Ubuntu Server | 192.168.1.34 | 80 y 443 |
| Control Radial - Frontend | 192.168.1.76 | 3005 |
| Control Radial - Backend | 192.168.1.76 | 3001 |
| HogarPro - Frontend | 192.168.1.77 | 3008 |
| HogarPro - Backend | 192.168.1.77 | 3001 |

## 3. Rutas de acceso

- Control Radial: https://192.168.1.34/radial/
- HogarPro: https://192.168.1.34/hogarpro/
- API de Control Radial: https://192.168.1.34/api/

El certificado SSL utilizado es autofirmado, por lo que el navegador puede mostrar una advertencia de seguridad.

## 4. Tecnologías utilizadas

- Ubuntu Server 24.04.5 LTS.
- NGINX.
- Python 3.
- systemd.
- OpenSSL.
- UFW.
- ApacheBench.

## 5. Balanceo de carga

Se configuró un upstream de NGINX con tres servidores de prueba locales:

- Puerto 9001.
- Puerto 9002.
- Puerto 9003.

Se verificó la distribución Round Robin, la detección de indisponibilidad y la reincorporación de un servidor después de recuperarse.

Estos servidores son independientes de las aplicaciones Control Radial y HogarPro.

## 6. Monitor de disponibilidad

Se desarrolló `src/monitor.py`, que comprueba periódicamente:

- Control Radial - Frontend.
- Control Radial - API.
- HogarPro - Frontend.

El monitor registra los estados mediante el journal de systemd.

## 7. Servicio systemd

El monitor se ejecuta mediante `balanceador-monitor.service`.

Se configuraron:

- Reinicio automático ante fallos.
- Límite de CPU del 20%.
- Límite de memoria de 64 MB.
- Máximo de 20 tareas.

También se configuró un override de systemd para NGINX con límites de recursos y política de reinicio.

## 8. Instalación

Clonar el repositorio:

```bash
git clone https://github.com/jeanphoollanchodelgado-sudo/balanceador-proxy-ssl-p7.git
cd balanceador-proxy-ssl-p7
```

Ejecutar el instalador:

```bash
sudo ./scripts/setup.sh
```

## 9. Verificación

Comprobar NGINX:

```bash
sudo systemctl status nginx
```

Comprobar el monitor:

```bash
sudo systemctl status balanceador-monitor
```

Consultar los registros:

```bash
sudo journalctl -u balanceador-monitor -f
```

Validar NGINX:

```bash
sudo nginx -t
```

## 10. Estructura del repositorio

- `src/`: código fuente Python.
- `systemd/`: unidades y configuración de servicios.
- `scripts/`: instalador automático.
- `nginx/`: configuración del proxy inverso y balanceador.
- `docs/`: informe técnico.
- `slides/`: presentación.
- `evidencias/`: capturas de las pruebas.

## 11. Repositorio

https://github.com/jeanphoollanchodelgado-sudo/balanceador-proxy-ssl-p7
