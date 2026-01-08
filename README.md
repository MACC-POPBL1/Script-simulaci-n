# Fake Miner & Fake Pool

Este proyecto simula el comportamiento de un minero y un pool de criptomonedas (Monero).

## Archivos

- **fake_miner.py**: Simula un minero que se conecta a un pool, realiza login, recibe trabajos, calcula hashes falsos y envía shares. Genera tráfico y logs similares a los de un minero real.
- **fake_pool.py**: (Implementación esperada) Simula el servidor pool que recibe conexiones de mineros y responde con trabajos.

## Uso

1. Ejecuta el pool simulado.
2. Ejecuta el minero simulado:
   ```
   *********** Terminal *********
   python fake_pool.py
   python fake_miner.py
   ```
3. Observa los logs en consola para ver el tráfico y las acciones simuladas.

## Requisitos

- Python 3.x

## Propósito

- Simulación de tráfico de minería para pruebas de detección, análisis de red y aprendizaje.