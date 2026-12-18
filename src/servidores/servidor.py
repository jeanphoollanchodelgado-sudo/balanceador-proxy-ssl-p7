from http.server import BaseHTTPRequestHandler, HTTPServer
import sys
import json

class Servidor(BaseHTTPRequestHandler):

    def do_GET(self):
        respuesta = {
            "servidor": sys.argv[2],
            "puerto": int(sys.argv[1]),
            "mensaje": "Solicitud atendida correctamente",
            "ruta": self.path
        }

        contenido = json.dumps(respuesta, indent=4).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(contenido)))
        self.end_headers()
        self.wfile.write(contenido)

puerto = int(sys.argv[1])
nombre = sys.argv[2]

servidor = HTTPServer(("127.0.0.1", puerto), Servidor)

print(f"{nombre} escuchando en el puerto {puerto}")

servidor.serve_forever()