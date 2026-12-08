# Sistema bancario de escritorio
Examen práctico final · Programación Orientada a Objetos
Matias Castellanos Luna · 3IRD3MBIS

Aplicación educativa con dinero y clientes ficticios. No es un sistema bancario de producción.

## Instalación desde cero (Windows / PyCharm)
1. Instalar Python 3.10 o superior desde https://www.python.org/downloads/ (marcar Add Python to PATH) y PyCharm.
2. Descomprimir el proyecto o clonar el repositorio una vez publicado. Abrir la carpeta SistemaBancario en PyCharm (File > Open).
3. Seleccionar un intérprete Python 3.10+ en Settings > Project > Python Interpreter. No hay dependencias externas para la aplicación.
4. En la terminal de PyCharm ejecutar `python -m tkinter` para verificar Tkinter. En Linux puede requerirse instalar python3-tk mediante el gestor de paquetes del sistema.
5. Ejecutar `python inicializar_bd.py` (opcional: main.py también inicializa la base automáticamente).
6. Ejecutar `python main.py` o hacer clic derecho en main.py > Run.
7. Ejecutar `python -m unittest -v` para las pruebas de reglas y persistencia. `python prueba_interfaz.py` verifica los botones con una base temporal y requiere un escritorio gráfico. La opción adicional `--capturas` requiere Pillow; no es necesaria para usar la aplicación.

## Manual de usuario
- Abrir cuenta: escribir nombre y apellido, por ejemplo Ana López; pulsar Crear cuenta. Se asigna un número único y se selecciona automáticamente.
- Buscar: introducir el número mostrado (por ejemplo 0001) y pulsar Buscar. Aparecen titular, saldo e historial.
- Depositar: introducir 1000.00 y pulsar Depositar. Usar punto decimal, sin separadores de miles ni símbolo monetario.
- Retirar: introducir 350.00 y pulsar Retirar. El saldo debe quedar en 650.00. Los errores aparecen al pie de la ventana.
- Historial: cada fila muestra fecha local con zona horaria, operación, importe y saldo resultante.
- Cerrar con la X y volver a ejecutar. Buscar la misma cuenta para recuperar los datos.
- La base banco.sqlite3 se crea junto a banco.py. No borrarla si se desea conservar los datos. Para repetir una demostración desde cero, usar una carpeta nueva o respaldar la base antes de retirarla.

## Arquitectura y explicación oral
InterfazBanco (main.py) recibe eventos de botones, llama a Banco y actualiza los controles. Banco (banco.py) valida nombre, cuenta e importe y delega la persistencia en BaseDatos. BaseDatos crea tablas, ejecuta consultas parametrizadas y guarda saldo y movimiento en una única transacción BEGIN IMMEDIATE. Si ocurre una excepción, el contexto de conexión revierte los cambios. Los importes se representan con centavos enteros, evitando errores de coma flotante. Las cuentas tienen clave primaria autoincremental; los movimientos tienen clave foránea a la cuenta.

## Publicación en GitHub
Crear un repositorio nuevo, público si la política escolar lo permite. Descomprimir el ZIP, entrar a SistemaBancario y subir los archivos y la carpeta evidencias mediante Add file > Upload files (o Git). No subir bases con datos personales. Confirmar los cambios, comprobar que README.md aparece y copiar la URL del repositorio para Teams. Si es privado, conceder acceso al evaluador. El repositorio no está publicado todavía.

## Evidencias
Consultar PRUEBAS.md y la carpeta evidencias. Las imágenes son capturas reales de Tkinter en Linux; el diseño puede variar ligeramente en Windows.
