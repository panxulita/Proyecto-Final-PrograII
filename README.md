
# Sistema de Gestión de Arriendo de Equipamiento Deportivo

**Proyecto Final – Evaluación 3**  
**Asignatura:** Programación II  

## 1. Descripción del proyecto

El Sistema de Gestión de Arriendo de Equipamiento Deportivo es una aplicación de escritorio desarrollada en Python, cuyo objetivo es facilitar la administración de categorías, equipos deportivos, clientes y arriendos.

El sistema permite registrar, consultar, modificar y eliminar información, administrar la disponibilidad del inventario, gestionar arriendos y procesar devoluciones.

Además, incorpora validaciones para evitar inconsistencias en los datos y gráficos estadísticos que permiten visualizar información obtenida directamente desde la base de datos.

La aplicación utiliza SQLite para almacenar la información de manera persistente y SQLAlchemy ORM para gestionar las operaciones con la base de datos.

### Integrantes
- Francisca Alvarado
- Camila Fuentes

## 2. Tecnologías utilizadas

- **Python 3:** lenguaje de programación utilizado para desarrollar la aplicación.
- **Tkinter:** biblioteca utilizada para construir la interfaz gráfica.
- **SQLAlchemy ORM:** herramienta para gestionar las entidades y operaciones de la base de datos.
- **SQLite:** sistema de base de datos utilizado para almacenar la información.
- **Matplotlib:** biblioteca utilizada para generar gráficos estadísticos.
- **Factory Method:** patrón de diseño creacional utilizado para organizar la creación de equipos deportivos.

## 3. Instalación

Para ejecutar el proyecto, se deben seguir los siguientes pasos:

### 3.1. Descargar el repositorio

Clonar o descargar el repositorio desde GitHub y abrir la carpeta del proyecto en Visual Studio Code.

### 3.2. Crear un entorno virtual

Este paso es opcional.

```bash
python -m venv venv
```

### 3.3. Activar el entorno virtual

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3.4. Instalar las dependencias

Ejecutar el siguiente comando:

```bash
pip install -r requirements.txt
```

Tkinter normalmente viene incluido con Python en Windows y macOS. En Linux puede requerir una instalación adicional.

## 4. Ejecución del proyecto

Para iniciar la aplicación, ejecutar desde la carpeta raíz:

```bash
python main.py
```

Al iniciar el programa, se ejecuta la función `crear_tablas()`, que utiliza SQLAlchemy para crear las tablas de la base de datos cuando estas todavía no existen.

La base de datos se denomina `arriendos.db` y se genera en la raíz del proyecto.

Los registros permanecen almacenados al cerrar y volver a abrir la aplicación, siempre que no se elimine el archivo de la base de datos.

## 5. Estructura del proyecto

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

## 6. Modelo de datos

El sistema utiliza cuatro entidades principales para organizar y relacionar la información.

| Entidad | Atributos principales | Relaciones |
|---|---|---|
| Categoría | id, nombre, descripción | Una categoría puede tener muchos equipos. |
| Equipo | id, nombre, tipo_equipo, categoria_id, precio_diario, stock_total, stock_disponible | Pertenece a una categoría y puede tener varios arriendos. |
| Cliente | id, nombre, correo, teléfono | Un cliente puede tener varios arriendos. |
| Arriendo | id, equipo_id, cliente_id, fecha_inicio, fecha_fin_prevista, cantidad, estado | Se relaciona con un equipo y un cliente. |

### 6.1. Relaciones entre entidades

- Una categoría puede estar asociada a varios equipos.
- Cada equipo pertenece a una categoría.
- Un equipo puede tener varios registros de arriendo.
- Un cliente puede realizar varios arriendos.
- Cada arriendo corresponde a un equipo y a un cliente.

Las relaciones se implementan mediante SQLAlchemy utilizando `relationship()` y `back_populates`.

### 6.2. Diferencia entre categoría y tipo de equipo

El sistema utiliza dos atributos diferentes para clasificar los equipos:

**Categoría:** representa el deporte o actividad al que pertenece el equipamiento. Algunos ejemplos son Fútbol, Tenis, Básquetbol y Gimnasio.

**Tipo de equipo:** identifica la clase de objeto que se registra y permite seleccionar la fábrica correspondiente mediante Factory Method. Los tipos implementados son:

- Balón.
- Raqueta.
- Pesa.

Por ejemplo, un balón de fútbol puede tener la categoría Fútbol y el tipo de equipo balon.

### 6.3. Restricciones de integridad

Se utilizan restricciones `CheckConstraint` para mantener la consistencia de los datos:

- El precio diario debe ser mayor que cero.
- El stock total no puede ser negativo.
- El stock disponible no puede ser negativo.
- El stock disponible no puede superar el stock total.
- La cantidad de unidades arrendadas debe ser mayor que cero.
- El estado del arriendo debe ser ACTIVO o DEVUELTO.
- La fecha de término prevista no puede ser anterior a la fecha de inicio.
- El nombre de la categoría debe ser único.
- El correo del cliente debe ser único.

Además, se activan las claves foráneas de SQLite mediante `PRAGMA foreign_keys=ON`.

## 7. Funcionalidades principales

### 7.1. Gestión de categorías

- Registrar nuevas categorías.
- Consultar categorías existentes.
- Modificar información.
- Evitar categorías duplicadas.
- Eliminar categorías cuando no tengan equipos asociados.
- Validar que los campos obligatorios estén completos.

### 7.2. Gestión de equipos

- Registrar equipos deportivos.
- Asociar equipos a una categoría.
- Seleccionar el tipo de equipo: balón, raqueta o pesa.
- Definir precio diario y stock total.
- Inicializar automáticamente el stock disponible.
- Consultar equipos registrados y su disponibilidad.
- Modificar información de los equipos.
- Evitar modificar el stock por debajo de las unidades actualmente arrendadas.
- Impedir la eliminación de equipos que tengan arriendos asociados.

### 7.3. Gestión de clientes

- Registrar clientes.
- Consultar información.
- Modificar datos personales.
- Validar el formato básico del correo electrónico.
- Evitar correos duplicados.
- Impedir la eliminación de clientes que tengan arriendos asociados.

### 7.4. Gestión de arriendos

- Registrar arriendos asociados a clientes y equipos.
- Validar que el equipo y el cliente existan.
- Validar que la cantidad solicitada sea mayor que cero.
- Comprobar que exista stock suficiente.
- Descontar automáticamente las unidades arrendadas.
- Consultar arriendos activos.
- Consultar el historial completo.
- Registrar devoluciones.
- Restituir las unidades al inventario.
- Evitar devoluciones duplicadas.
- Permitir eliminar registros de arriendo restituyendo previamente el stock cuando corresponda.

### 7.5. Estadísticas y gráficos

El sistema incorpora dos gráficos desarrollados con Matplotlib:

**1. Arriendos por categoría**

Representa la cantidad de operaciones de arriendo agrupadas por categoría.

**2. Equipos más arrendados**

Representa los equipos que registran una mayor cantidad de operaciones de arriendo.

Los gráficos utilizan información obtenida desde la base de datos mediante el historial de arriendos.

Se utiliza `Counter` para contabilizar las operaciones y Matplotlib para representar los resultados mediante gráficos de barras.

## 8. Reglas de negocio y validaciones

El sistema contempla las siguientes reglas:

- No permite registrar nombres vacíos.
- No permite registrar precios diarios iguales o inferiores a cero.
- No permite ingresar cantidades de stock negativas.
- No permite arrendar cantidades superiores al stock disponible.
- No permite registrar arriendos con equipos o clientes inexistentes.
- No permite utilizar cantidades iguales o inferiores a cero.
- No permite establecer una fecha de término anterior a la fecha de inicio.
- No permite registrar fechas de inicio anteriores al día actual.
- No permite devolver un arriendo que ya fue devuelto.
- No permite que una devolución supere el stock total permitido.
- No permite eliminar equipos o clientes que tengan arriendos asociados.
- No permite modificar el stock total por debajo de las unidades actualmente arrendadas.
- Al registrar una devolución, el stock disponible se actualiza automáticamente.
- Las operaciones de registro, modificación y devolución utilizan transacciones de SQLAlchemy.
- La información permanece almacenada al cerrar y volver a abrir la aplicación.

## 9. Patrón de diseño Factory Method

El proyecto implementa el patrón de diseño creacional **Factory Method**, cuyo propósito es delegar la creación de objetos a clases especializadas, separando esta responsabilidad de la lógica principal del sistema.

### 9.1. Implementación en el proyecto

La implementación se encuentra en el archivo:

`backend/fabrica.py`

Se define una clase abstracta llamada `FabricaEquipo`, que hereda de `ABC` y declara el método abstracto `crear_equipo()`, utilizando el decorador `@abstractmethod`.

A partir de esta clase se implementan tres fábricas concretas:

- **FabricaBalon:** crea objetos Equipo y asigna el tipo de equipo "balon".
- **FabricaRaqueta:** crea objetos Equipo y asigna el tipo de equipo "raqueta".
- **FabricaPesa:** crea objetos Equipo y asigna el tipo de equipo "pesa".

Cada fábrica implementa el método `crear_equipo()` y recibe los siguientes parámetros:

- Nombre del equipo.
- Identificador de la categoría.
- Precio diario.
- Stock total.

Además, establece automáticamente el stock disponible igual al stock total, ya que todas las unidades de un equipo nuevo se encuentran disponibles para arrendar.

### 9.2. Selección de la fábrica

El módulo contiene la función `obtener_fabrica(tipo_equipo)`, que utiliza un diccionario para relacionar cada tipo de equipo con su fábrica correspondiente.

| Tipo de equipo | Fábrica |
|---|---|
| balon | FabricaBalon |
| raqueta | FabricaRaqueta |
| pesa | FabricaPesa |

La función utiliza `strip()` y `lower()` para normalizar el texto recibido.

Si el tipo solicitado no existe en el diccionario, genera una excepción `ValueError`, indicando que el tipo de equipo no es reconocido.

### 9.3. Integración con el backend

El patrón se conecta con la lógica de negocio mediante el archivo `backend/equipos.py`, específicamente en la función `registrar_equipo()`.

El proceso de creación funciona de la siguiente manera:

1. La interfaz gráfica recibe los datos ingresados por el usuario.
2. El backend valida el nombre, el precio, el stock y el tipo de equipo.
3. Comprueba que la categoría seleccionada exista en la base de datos.
4. Utiliza `obtener_fabrica(tipo_equipo)` para seleccionar la fábrica correspondiente.
5. Ejecuta `fabrica.crear_equipo()` para construir el objeto.
6. Agrega el objeto creado a la sesión de SQLAlchemy.
7. Finalmente, SQLAlchemy almacena el registro en SQLite.

### 9.4. Integración con el modelo ORM

El modelo `Equipo`, definido en `modelos.py`, incorpora el atributo `tipo_equipo`, que permite almacenar el tipo de equipamiento creado.

Las tres fábricas generan instancias del mismo modelo persistente `Equipo`, pero cada una configura un valor diferente para identificar su tipo.

Esto permite mantener una estructura de almacenamiento común y diferenciar los equipos registrados.

### 9.5. Importancia y ventajas del patrón

La implementación de Factory Method permite:

- Separar la creación de objetos de la lógica de negocio.
- Centralizar el proceso de construcción de equipos.
- Evitar repetir la lógica de inicialización de los objetos en distintos lugares del sistema.
- Facilitar la incorporación de nuevos tipos de equipamiento mediante nuevas fábricas concretas.
- Mejorar la organización, reutilización y mantenimiento del código.

En conclusión, Factory Method permite que el sistema seleccione una fábrica especializada según el tipo de equipamiento solicitado, genere el objeto correspondiente y posteriormente lo integre al modelo ORM para su almacenamiento en la base de datos.

## 10. Pruebas de demostración

Se realizaron pruebas funcionales directamente en la aplicación para comprobar las operaciones principales del sistema.

| N.º | Prueba realizada | Resultado esperado | Resultado obtenido |
|---|---|---|---|
| 1 | Registrar una categoría y un equipo con stock total de 5 unidades. | Stock disponible igual a 5. | Correcto |
| 2 | Registrar un arriendo de 2 unidades. | Stock disponible igual a 3 y estado ACTIVO. | Correcto |
| 3 | Intentar arrendar 4 unidades adicionales. | Rechazar la operación por stock insuficiente. | Correcto |
| 4 | Registrar la devolución de las 2 unidades. | Stock disponible igual a 5 y estado DEVUELTO. | Correcto |
| 5 | Intentar devolver nuevamente el mismo arriendo. | Rechazar la devolución duplicada. | Correcto |
| 6 | Cerrar y volver a abrir la aplicación y consultar los gráficos. | Mantener los datos y generar los gráficos desde la base de datos. | Correcto |

También se verificó el funcionamiento de las operaciones CRUD, las validaciones de datos y la protección de registros relacionados.

## 11. Capturas de pantalla

### 11.1. Ventana principal

![Ventana principal del sistema](capturas/01_principal.png)

### 11.2. Registro de equipos con stock inicial de 5 unidades

![Equipos registrados con stock total y disponible de 5](capturas/02_equipo_stock5.png)

### 11.3. Registro de arriendo de 2 unidades

![Arriendo registrado con estado ACTIVO](capturas/03_arriendo_2.png)

### 11.4. Validación de stock insuficiente

![Mensaje de rechazo por stock insuficiente](capturas/04_rechazo_4.png)

### 11.5. Registro de devolución

![Arriendo con estado DEVUELTO](capturas/05_devolucion.png)

### 11.6. Validación de devolución duplicada

![Mensaje de rechazo de devolución duplicada](capturas/06_devolucion_duplicada.png)

### 11.7. Gráficos estadísticos y persistencia de datos

![Gráficos de arriendos por categoría y equipos más arrendados](capturas/07_graficos.png)

### 11.8. Validación de eliminación de equipos asociados a arriendos

![Mensaje que impide eliminar equipos con arriendos asociados](capturas/08_registro_vinculado.png)

## 12. Fuentes consultadas

### Matplotlib
- Documentación oficial de Matplotlib – Tutorials:  
  https://matplotlib.org/stable/tutorials/index.html

### Tkinter
- Python Software Foundation – Documentación oficial de Tkinter:
  https://docs.python.org/3/library/tkinter.html

### Factory Method
- Refactoring Guru – Patrón de diseño Factory Method:  
  https://refactoring.guru/es/design-patterns/factory-method

