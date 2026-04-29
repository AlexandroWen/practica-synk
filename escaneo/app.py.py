import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/ping')
def ping():
    # VULNERABILIDAD GRAVE: Inyección de Comandos OS
    # Toma datos del usuario sin limpiar y los ejecuta en la terminal.
    # Un atacante podría enviar: 8.8.8.8; cat /etc/shadow
    target_ip = request.args.get('ip', '127.0.0.1')
    comando = "ping -c 1 " + target_ip
    
    # os.popen ejecuta el comando directamente en el sistema operativo
    resultado = os.popen(comando).read()
    return f"<pre>{resultado}</pre>"

if __name__ == '__main__':
    # VULNERABILIDAD: Modo debug activado en producción
    app.run(debug=True, host='0.0.0.0')