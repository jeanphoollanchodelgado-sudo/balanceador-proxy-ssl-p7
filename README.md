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


## 12. Despliegue y administración de servicios

### 12.1. Iniciar los servicios

```bash
sudo systemctl start nginx
sudo systemctl start balanceador-monitor
sudo systemctl start balanceador-instancia1
sudo systemctl start balanceador-instancia2
sudo systemctl start balanceador-instancia3
```

### 12.2. Reiniciar los servicios

```bash
sudo systemctl restart nginx
sudo systemctl restart balanceador-monitor
```

### 12.3. Detener los servicios

```bash
sudo systemctl stop balanceador-monitor
sudo systemctl stop balanceador-instancia1
sudo systemctl stop balanceador-instancia2
sudo systemctl stop balanceador-instancia3
sudo systemctl stop nginx
```

### 12.4. Verificar el estado

```bash
sudo systemctl status nginx
sudo systemctl status balanceador-monitor
sudo systemctl status balanceador-instancia1
sudo systemctl status balanceador-instancia2
sudo systemctl status balanceador-instancia3
```

### 12.5. Verificar los puertos

```bash
sudo ss -lntp | grep -E ':80|:443|:9001|:9002|:9003'
```

### 12.6. Probar Control Radial

```bash
curl -k -I https://192.168.1.34/radial/
curl -k https://192.168.1.34/api/ahora
```

### 12.7. Probar HogarPro

```bash
curl -k -I https://192.168.1.34/hogarpro/
curl -k https://192.168.1.34/hogarpro/api/health
```

### 12.8. Comprobar balanceo Round Robin

```bash
for i in {1..9}; do
  curl -s http://127.0.0.1/prueba/
  echo
done
```

### 12.9. Consultar registros

```bash
sudo journalctl -u balanceador-monitor -f
```

Para consultar los registros de las instancias:

```bash
sudo journalctl -u balanceador-instancia1
sudo journalctl -u balanceador-instancia2
sudo journalctl -u balanceador-instancia3
```

### 12.10. Validar HTTPS y NGINX

```bash
sudo nginx -t
curl -k -I https://192.168.1.34
```

### 12.11. Comprobar WebSocket

El endpoint configurado para WebSocket es:

```text
wss://192.168.1.34/api/vivo
```

La conexión debe verificarse mediante un cliente WebSocket compatible.
listo

