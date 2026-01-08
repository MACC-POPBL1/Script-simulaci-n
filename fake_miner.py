# Imports

import socket      # Permite crear conexiones de red TCP
import json        # Para codificar/decodificar mensajes JSON (Stratum)
import time        # Manejo de tiempos y pausas
import random      # Generación de valores aleatorios (simulación)
import logging     # Registro de eventos (logs)
import threading   # Para simular múltiples mineros/procesos

# Configuración del minero simulado

# Dirección IP del pool (localhost en este caso)
POOL_HOST = "127.0.0.1"

# Puerto donde escucha el pool
POOL_PORT = 3333

# Wallet falsa (simulación de Monero)
WALLET = "48fFakeMoneroWallet123456789"

# User-Agent del minero (imitando XMRig real)
MINER_AGENT = "XMRig/6.21.0"

# Tiempo de espera antes de reconectar si falla la conexión
RECONNECT_DELAY = 5

# Configuración logging
logging.basicConfig(
    level=logging.INFO,                        # Nivel de log INFO
    format="[%(asctime)s] net %(message)s",    # Formato del mensaje
    datefmt="%Y-%m-%d %H:%M:%S"                # Formato de fecha
)

# Funciones auxiliares
def send_json(sock, data):
    """
    Envía un mensaje JSON por el socket.
    Añade salto de línea como hace el protocolo Stratum.
    """
    msg = json.dumps(data) + "\n"
    sock.sendall(msg.encode())
    logging.info(f"→ {data['method']}")  # Log del método enviado


def simulate_dns_and_tls(thread_id):
    """
    Simula la fase previa de red:
    - Resolución DNS
    - Inicio de handshake TLS
    (solo logs, no red real)
    """
    logging.info(f"[Miner {thread_id}] DNS query: pool.supportxmr.com")
    logging.info(f"[Miner {thread_id}] DNS response: 185.71.65.12")
    logging.info(f"[Miner {thread_id}] TLS handshake started (TLSv1.2)")
    logging.info(f"[Miner {thread_id}] SNI: pool.supportxmr.com")


def receive_job():
    """
    Simula la recepción de un trabajo de minería desde el pool.
    Retorna un job falso con los campos típicos de Stratum.
    """
    return {
        "job_id": hex(random.randint(1000, 9999)),  # ID aleatorio del job
        "blob": "0b0b9c4a" * 8,                      # Datos a minar (fake)
        "target": "f7ffffffff"                      # Dificultad objetivo
    }


def submit_share(sock, job, thread_id):
    """
    Simula el envío de una share al pool.
    """
    submit_msg = {
        "id": 2,
        "method": "submit",
        "params": {
            "job_id": job["job_id"],                       # Job trabajado
            "nonce": hex(random.randint(0, 65535)),        # Nonce aleatorio
            "result": hex(random.getrandbits(128))         # Hash simulado
        }
    }
    send_json(sock, submit_msg)
    logging.info(f"[Miner {thread_id}] share submitted")


def simulate_performance(thread_id):
    """
    Simula el rendimiento del minero: uso de CPU, memoria y hashrate.
    """
    cpu_usage = random.uniform(40, 95)  # Porcentaje ficticio de CPU
    mem_usage = random.uniform(100, 500)  # MB ficticios de RAM
    hashrate = random.uniform(200, 1200)  # H/s ficticio
    logging.info(
        f"[Miner {thread_id}] CPU: {cpu_usage:.1f}% | Mem: {mem_usage:.1f}MB | Hashrate: {hashrate:.1f} H/s"
    )

# Minería simulada
def fake_miner(thread_id=1):
    """
    Simula el comportamiento completo de un minero de criptomonedas:
    - Conexión al pool
    - Login Stratum
    - Recepción de trabajos
    - Cálculo (sleep)
    - Envío de shares
    - Tráfico de red persistente
    - Simulación de rendimiento
    """
    while True:
        try:
            # Simulación de fase previa de red
            simulate_dns_and_tls(thread_id)
            logging.info(f"[Miner {thread_id}] connecting to pool {POOL_HOST}:{POOL_PORT}")

            # Crea conexión TCP con el pool
            sock = socket.create_connection((POOL_HOST, POOL_PORT))

            # --------------------------
            # LOGIN STRATUM
            # --------------------------
            login_msg = {
                "id": 1,
                "method": "login",
                "params": {
                    "login": WALLET,        # Wallet del minero
                    "pass": "x",            # Password dummy
                    "agent": MINER_AGENT    # Identificación del minero
                }
            }
            send_json(sock, login_msg)

            # Inicialización de métricas de red
            start_time = time.time()
            bytes_out = 0
            bytes_in = 0

            # --------------------------
            # LOOP DE MINERÍA
            # --------------------------
            while True:
                # Simula recepción de trabajo
                job = receive_job()
                logging.info(f"[Miner {thread_id}] new job received id={job['job_id']}")

                # Simula tiempo de cómputo (hashing)
                time.sleep(random.uniform(2, 5))

                # Simula rendimiento
                simulate_performance(thread_id)

                # Envío de la share calculada
                submit_share(sock, job, thread_id)

                # Simulación de tráfico de red
                bytes_out += random.randint(500, 1500)
                bytes_in += random.randint(100, 400)

                # Simula aceptación o rechazo de share
                if random.random() > 0.2:
                    logging.info(f"[Miner {thread_id}] share accepted ✓")
                else:
                    logging.warning(f"[Miner {thread_id}] share rejected ✗")

                # Tiempo total de conexión
                duration = int(time.time() - start_time)

                # Log estilo NetFlow / Zeek
                logging.info(
                    f"[Miner {thread_id}] NetFlow: bytes_out={bytes_out}B "
                    f"bytes_in={bytes_in}B duration={duration}s"
                )

        except Exception as e:
            # Manejo de errores y reconexión
            logging.error(f"[Miner {thread_id}] connection lost ({e})")
            logging.info(f"[Miner {thread_id}] reconnecting in {RECONNECT_DELAY} seconds")
            time.sleep(RECONNECT_DELAY)


# Punto de entrada
if __name__ == "__main__":
    # Simula varios procesos/hilos de minería
    num_miners = 3  # Cambia este valor para simular más o menos procesos
    threads = []
    for i in range(num_miners):
        t = threading.Thread(target=fake_miner, args=(i+1,))
        t.daemon = True
        t.start()
    while True:
        time.sleep(1)