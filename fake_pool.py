# Importa el módulo socket para crear comunicaciones de red
import socket

# Importa logging para registrar mensajes con timestamp y nivel
import logging

# Dirección IP donde el servidor escuchará
# "0.0.0.0" significa: aceptar conexiones desde cualquier interfaz de red
HOST = "0.0.0.0"

# Puerto TCP en el que el servidor escuchará
PORT = 3333

# Configuración básica del sistema de logging
logging.basicConfig(
    level=logging.INFO,                         # Nivel INFO (no DEBUG)
    format="[%(asctime)s] pool %(message)s",    # Formato del mensaje
    datefmt="%Y-%m-%d %H:%M:%S"                 # Formato de fecha/hora
)

# Crea un socket TCP usando IPv4
# AF_INET  -> IPv4
# SOCK_STREAM -> TCP
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:

    # Asocia el socket a la IP y puerto definidos
    server.bind((HOST, PORT))

    # Pone el socket en modo escucha
    # listen(1) indica que solo se permite 1 conexión en cola
    server.listen(1)

    # Registra que el servidor está escuchando
    logging.info(f"listening on {HOST}:{PORT}")

    # Espera de forma bloqueante una conexión entrante
    # conn: socket del cliente
    # addr: dirección IP y puerto del cliente
    conn, addr = server.accept()

    # Context manager para cerrar automáticamente la conexión
    with conn:
        logging.info(f"connection from {addr}")

        # Bucle infinito para recibir datos del cliente
        while True:

            # Recibe hasta 4096 bytes desde el cliente
            data = conn.recv(4096)

            # Si no hay datos, el cliente se ha desconectado
            if not data:
                logging.info("client disconnected")
                break

            # Convierte los bytes a string
            # errors="ignore" evita errores si hay bytes inválidos
            # strip() elimina saltos de línea y espacios
            message = data.decode(errors="ignore").strip()

            # Registra el mensaje recibido
            logging.info(f"received: {message}")
