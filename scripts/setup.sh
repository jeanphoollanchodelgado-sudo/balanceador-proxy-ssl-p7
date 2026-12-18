

#!/bin/bash
set -e

# Verificar que se ejecute como administrador
if [ "$(id -u)" -ne 0 ]; then
    echo "Ejecuta este script con sudo."
    exit 1
fi

PROYECTO="/home/admins/balanceador-proxy-ssl-p7"

echo "Verificando certificados SSL..."

# Crear certificado autofirmado si no existe
if [ ! -f /etc/ssl/certs/balanceador.crt ] || \
   [ ! -f /etc/ssl/private/balanceador.key ]; then

    mkdir -p /etc/ssl/private
    chmod 700 /etc/ssl/private

    openssl req -x509 -nodes -days 365 \
      -newkey rsa:2048 \
      -keyout /etc/ssl/private/balanceador.key \
      -out /etc/ssl/certs/balanceador.crt \
      -subj "/CN=192.168.1.34" \
      -addext "subjectAltName=IP:192.168.1.34"

    chmod 600 /etc/ssl/private/balanceador.key
fi

echo "Instalando configuracion de NGINX..."

mkdir -p /etc/systemd/system/nginx.service.d

cp "$PROYECTO/nginx/balanceador.conf" \
   /etc/nginx/sites-available/balanceador

ln -sfn /etc/nginx/sites-available/balanceador \
   /etc/nginx/sites-enabled/balanceador

cp "$PROYECTO/systemd/nginx-override.conf" \
   /etc/systemd/system/nginx.service.d/override.conf

echo "Instalando servicios systemd..."

cp "$PROYECTO/systemd/balanceador-monitor.service" \
   /etc/systemd/system/balanceador-monitor.service

cp "$PROYECTO/systemd/balanceador-instancia1.service" \
   /etc/systemd/system/balanceador-instancia1.service

cp "$PROYECTO/systemd/balanceador-instancia2.service" \
   /etc/systemd/system/balanceador-instancia2.service

cp "$PROYECTO/systemd/balanceador-instancia3.service" \
   /etc/systemd/system/balanceador-instancia3.service

echo "Configurando firewall..."

ufw allow OpenSSH
ufw allow 80/tcp
ufw allow 443/tcp

echo "Recargando systemd..."
systemctl daemon-reload

echo "Validando NGINX..."
nginx -t

echo "Reiniciando servicios..."

systemctl restart nginx

systemctl enable --now balanceador-monitor
systemctl enable --now balanceador-instancia1
systemctl enable --now balanceador-instancia2
systemctl enable --now balanceador-instancia3

echo "Instalacion completada."

echo "Estado de NGINX:"
systemctl --no-pager status nginx

echo "Estado del monitor:"
systemctl --no-pager status balanceador-monitor

echo "Estado de las instancias:"
systemctl --no-pager status balanceador-instancia1 balanceador-instancia2 balanceador-instancia3

echo "Estado del firewall:"
ufw status

