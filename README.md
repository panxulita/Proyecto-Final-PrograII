
# Sistema de Gestión de Arriendo de Equipamiento Deportivo

**Proyecto Final – Evaluación 3**  
**Programación II – Universidad Católica de Temuco**

## Descripción del proyecto

El Sistema de Gestión de Arriendo de Equipamiento Deportivo es una aplicación de escritorio desarrollada en Python, cuyo objetivo es facilitar la administración de categorías, equipos deportivos, clientes y arriendos.

El sistema permite registrar, consultar, modificar y eliminar información, gestionar la disponibilidad del inventario, registrar arriendos y procesar devoluciones. Además, incorpora validaciones para evitar errores en las operaciones y gráficos estadísticos que permiten visualizar información obtenida desde la base de datos.

La información se almacena de manera persistente utilizando SQLite y SQLAlchemy ORM.

**Integrantes:**
- Francisca Alvarado
- Camila Fuentes

## Tecnologías utilizadas

- **Python 3:** lenguaje de programación utilizado para desarrollar la aplicación.
- **Tkinter:** biblioteca utilizada para construir la interfaz gráfica.
- **SQLAlchemy ORM:** herramienta para gestionar la conexión y las operaciones con la base de datos.
- **SQLite:** sistema de base de datos utilizado para almacenar la información.
- **Matplotlib:** biblioteca utilizada para generar gráficos estadísticos.
- **Factory Method:** patrón de diseño creacional implementado para la creación de equipos deportivos.

## Instalación

Para ejecutar el proyecto, se deben seguir los siguientes pasos:

1. Clonar o descargar el repositorio desde GitHub.

2. Abrir la carpeta del proyecto en Visual Studio Code.

3. Crear un entorno virtual (opcional):

```bash
python -m venv venv
```

4. Activar el entorno virtual:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

5. Instalar las dependencias necesarias:

```bash
pip install -r requirements.txt
```

Tkinter viene incluido normalmente con Python en Windows y macOS. En Linux puede requerir su instalación adicional.

## Ejecución del proyecto

Para iniciar la aplicación, ejecutar el siguiente comando desde la carpeta raíz del proyecto:

```bash
python main.py
```

Al iniciar la aplicación, el sistema crea automáticamente las tablas de la base de datos si todavía no existen.

La base de datos utilizada se llama `arriendos.db`, se encuentra en la raíz del proyecto y conserva la información registrada al cerrar y volver a ejecutar la aplicación.

## Estructura del proyecto

```text
Proyecto-Final-PrograII/
│
├── main.py
├── conexion.py
├── modelos.py
│
├── backend/
│   ├── arriendos.py
│   ├── categorias.py
│   ├── clientes.py
│   ├── equipos.py
│   └── fabrica.py
│
├── interfaz/
│   ├── arriendos.py
│   ├── categorias.py
│   ├── clientes.py
│   ├── equipos.py
│   └── graficos.py
│
├── capturas/
│   ├── 01_principal.png
│   ├── 02_equipo_stock5.png
│   ├── 03_arriendo_2.png
│   ├── 04_rechazo_4.png
│   ├── 05_devolucion.png
│   ├── 06_devolucion_duplicada.png
│   ├── 07_graficos.png
│   └── 08_registro_vinculado.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Modelo de datos

El sistema utiliza cuatro entidades principales para organizar la información:

| Entidad | Atributos principales | Relaciones |
|---|---|---|
| Categoría | id, nombre, descripción | Una categoría puede tener muchos equipos. |
| Equipo | id, nombre, categoria_id, precio_diario, stock_total, stock_disponible | Pertenece a una categoría y puede tener varios arriendos. |
| Cliente | id, nombre, correo, teléfono | Un cliente puede tener varios arriendos. |
| Arriendo | id, equipo_id, cliente_id, fecha_inicio, fecha_fin_prevista, cantidad, estado | Pertenece a un equipo y a un cliente. |

### Restricciones de integridad

Se implementaron restricciones mediante `CheckConstraint` para mantener la consistencia de los datos:

- El precio diario debe ser mayor que cero.
- El stock total no puede ser negativo.
- El stock disponible no puede ser negativo.
- El stock disponible no puede superar el stock total.
- La cantidad de unidades arrendadas debe ser mayor que cero.
- Los nombres de categorías y los correos de clientes deben ser únicos.

Los estados de los arriendos son `ACTIVO` y `DEVUELTO`.

## Funcionalidades principales

### Gestión de categorías
- Registrar nuevas categorías.
- Consultar categorías existentes.
- Modificar información.
- Eliminar categorías cuando no tengan equipos asociados.

### Gestión de equipos
- Registrar equipos deportivos.
- Asociar equipos a una categoría.
- Definir precio diario y stock total.
- Consultar equipos y disponibilidad.
- Modificar información de los equipos.
- Evitar eliminar equipos que tengan arriendos asociados.

### Gestión de clientes
- Registrar clientes.
- Consultar información de clientes.
- Modificar datos.
- Eliminar clientes cuando no tengan arriendos asociados.

### Gestión de arriendos
- Registrar arriendos asociados a clientes y equipos.
- Validar que exista stock suficiente.
- Descontar automáticamente las unidades arrendadas del inventario.
- Consultar arriendos activos.
- Consultar el historial completo.
- Registrar devoluciones.
- Restituir las unidades al inventario.
- Evitar devoluciones duplicadas.

### Estadísticas y gráficos

El sistema incorpora dos gráficos desarrollados con Matplotlib:

1. **Arriendos por categoría:** muestra la cantidad de operaciones de arriendo agrupadas por categoría.
2. **Equipos más arrendados:** muestra los equipos con mayor cantidad de operaciones de arriendo.

Los gráficos obtienen la información directamente desde la base de datos.

## Reglas de negocio y validaciones

El sistema contempla las siguientes reglas:

- No permite registrar precios diarios iguales o inferiores a cero.
- No permite registrar cantidades de stock negativas.
- No permite arrendar cantidades superiores al stock disponible.
- No permite registrar arriendos con clientes o equipos inexistentes.
- No permite establecer una fecha de término anterior a la fecha de inicio.
- No permite devolver un arriendo que ya fue devuelto.
- No permite eliminar equipos o clientes que tengan arriendos asociados.
- Al registrar una devolución, el stock disponible se actualiza automáticamente.
- La información permanece almacenada al cerrar y volver a abrir la aplicación.

## Patrón de diseño Factory Method

El proyecto implementa el patrón de diseño creacional **Factory Method**, cuyo propósito es delegar la creación de objetos a clases especializadas, evitando que el código que utiliza dichos objetos tenga que encargarse directamente de su construcción.

### Implementación en el proyecto

El patrón se encuentra implementado en el archivo:

`backend/fabrica.py`

Se utiliza una clase abstracta llamada `FabricaEquipo`, que define el método `crear_equipo()`.

A partir de ella se implementan tres fábricas concretas:

- `FabricaBalon`
- `FabricaRaqueta`
- `FabricaPesa`

Cada fábrica crea un objeto de tipo `Equipo`, inicializando sus atributos y estableciendo el stock disponible igual al stock total.

La función `obtener_fabrica(tipo_equipo)` permite seleccionar la fábrica correspondiente según el tipo de equipamiento solicitado.

### Integración con SQLAlchemy

El módulo `backend/equipos.py` utiliza la función `obtener_fabrica()` para obtener la fábrica correspondiente y crear el equipo.

Posteriormente, el objeto creado se incorpora a la sesión de SQLAlchemy y se almacena en la base de datos SQLite.

### Importancia del patrón

La implementación permite centralizar la creación de equipos deportivos y separar esta responsabilidad de la lógica de registro y gestión.

De esta manera, se facilita la incorporación de nuevas fábricas y se mejora la organización, reutilización y mantenimiento del código.

## Pruebas de demostración

Se realizaron pruebas funcionales directamente en la aplicación para comprobar las operaciones principales del sistema.

| N.º | Prueba realizada | Resultado esperado | Resultado obtenido |
|---|---|---|---|
| 1 | Registrar una categoría y un equipo con stock total de 5 unidades. | Stock disponible igual a 5. | Correcto |
| 2 | Registrar un arriendo de 2 unidades. | Stock disponible igual a 3 y estado ACTIVO. | Correcto |
| 3 | Intentar arrendar 4 unidades adicionales. | Rechazar la operación por stock insuficiente. | Correcto |
| 4 | Registrar la devolución de las 2 unidades. | Stock disponible igual a 5 y estado DEVUELTO. | Correcto |
| 5 | Intentar devolver nuevamente el mismo arriendo. | Rechazar la devolución duplicada. | Correcto |
| 6 | Cerrar y volver a abrir la aplicación. Consultar los gráficos. | Mantener los datos y generar los gráficos desde la base de datos. | Correcto |

También se verificó que el sistema impida eliminar equipos que tengan arriendos asociados.

## Capturas de pantalla

Las siguientes imágenes muestran el funcionamiento de la aplicación y las pruebas realizadas.

### 1. Ventana principal

![Ventana principal del sistema](capturas/01_principal.png)

### 2. Registro de equipos con stock inicial de 5 unidades

![Equipos registrados con stock total y disponible de 5](capturas/02_equipo_stock5.png)

### 3. Registro de arriendo de 2 unidades

![Arriendo registrado con estado ACTIVO](capturas/03_arriendo_2.png)

### 4. Validación de stock insuficiente

![Mensaje de rechazo por stock insuficiente](capturas/04_rechazo_4.png)

### 5. Registro de devolución

![Arriendo con estado DEVUELTO](capturas/05_devolucion.png)

### 6. Validación de devolución duplicada

![Mensaje de rechazo de devolución duplicada](capturas/06_devolucion_duplicada.png)

### 7. Gráficos estadísticos y persistencia de datos

![Gráficos de arriendos por categoría y equipos más arrendados](capturas/07_graficos.png)

### 8. Validación de eliminación de equipos asociados a arriendos

![Mensaje que impide eliminar equipos con arriendos asociados](capturas/08_registro_vinculado.png)

## Fuentes consultadas

### Tkinter
- Documentación oficial de Python – Tkinter:  
  https://docs.python.org/es/3/library/tkinter.html

### Matplotlib
- Documentación oficial de Matplotlib – Tutorials:  
  https://matplotlib.org/stable/tutorials/index.html

### Factory Method
- Refactoring Guru – Patrón de diseño Factory Method:  
  https://refactoring.guru/es/design-patterns/factory-method

