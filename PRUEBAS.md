# Resultados de pruebas
Se utilizó una base temporal vacía y el titular ficticio Ana López. Se ejecutaron las pruebas unitarias y los botones reales de Tkinter. El reinicio gráfico destruye y reconstruye la ventana y abre una nueva conexión a la misma base; para demostrar un reinicio de proceso en clase, cerrar y volver a ejecutar main.py.

| Caso | Esperado | Obtenido | Movimientos | Evidencia |
|---|---|---|---:|---|
| Apertura | $0.00 | $0.00 | 0 | [Captura](evidencias/01_apertura.png) |
| Depósito 1000.00 | $1,000.00 | $1,000.00 | 1 | [Captura](evidencias/02_deposito.png) |
| Retiro 350.00 | $650.00 | $650.00 | 2 | [Captura](evidencias/03_retiro.png) |
| Retiro 700.00 | Rechazo, $650.00 | Rechazado, $650.00 | 2 | [Captura](evidencias/04_rechazo.png) |
| Depósito 10.999 | Rechazo, $650.00 | Rechazado, $650.00 | 2 | [Captura](evidencias/05_invalido.png) |
| Reapertura y búsqueda | $650.00 | $650.00 | 2 | [Captura](evidencias/06_reinicio.png) |
| Retiro 650.00 | $0.00 | $0.00 | 3 | [Captura](evidencias/07_saldo_cero.png) |

Las pruebas unitarias también verifican igualdad del historial completo antes y después de rechazos, números únicos, nombre incompleto, cuenta inexistente y otros importes inválidos. Resultados: [pruebas unitarias](evidencias/pruebas.txt) y [pruebas de interfaz](evidencias/interfaz.txt).
