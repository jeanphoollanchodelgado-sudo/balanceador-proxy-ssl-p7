
#!/bin/bash
set -e

# Verificar que se ejecute como administrador
if [ "$(id -u)" -ne 0 ]; then
    echo "Ejecuta este script con sudo."
    exit 1
fi

PROYECTO="/home/admins/balanceador-proxy-ssl-p7"

echo "Instalando configuracion de NGINX..."

# Crear directorios necesarios
mkdir -p /etc/systemd/system/nginx.service.d

# Copiar configuracion del proxy inverso
cp "$PROYECTO/nginx/balanceador.conf" \
   /etc/nginx/sites-available/balanceador

# Habilitar el sitio
ln -sfn /etc/nginx/sites-available/balanceador \
   /etc/nginx/sites-enabled/balanceador

# Copiar limites y politicas de NGINX
cp "$PROYECTO/systemd/nginx-override.conf" \
   /etc/systemd/system/nginx.service.d/override.conf

# Instalar el monitor
cp "$PROYECTO/systemd/balanceador-monitor.service" \
   /etc/systemd/system/balanceador-monitor.service

echo "Recargando configuracion de systemd..."
systemctl daemon-reload

echo "Validando NGINX..."
nginx -t

echo "Reiniciando servicios..."
systemctl restart nginx
systemctl enable --now balanceador-monitor

echo "Instalacion completada."
systemctl --no-pager status nginx
systemctl --no-pager status balanceador-monitor
