# MongoDB con Python: Instalación y conexión con PyMongo

PyMongo es el driver oficial de MongoDB para Python. Permite establecer conexiones con MongoDB Atlas y ejecutar operaciones sobre sus bases de datos.

## 1. Crear un entorno virtual

Crear un directorio para el proyecto:

```bash
mkdir python-test
cd python-test
```

Crear un entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual:

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

## 2. Instalar PyMongo

Instalar las dependencias mediante `pip`:

```bash
pip install pymongo dnspython
```

| Paquete     | Descripción                                                         |
| ----------- | ------------------------------------------------------------------- |
| `pymongo`   | Driver oficial de MongoDB para Python                               |
| `dnspython` | Biblioteca para resolver registros DNS utilizados en conexiones SRV |

> Las versiones modernas de PyMongo incluyen `dnspython` como dependencia, por lo que normalmente es suficiente ejecutar `pip install pymongo`.

## 3. Obtener la cadena de conexión (Connection String)

Desde MongoDB Atlas:

1. Acceder al proyecto.
2. Seleccionar el clúster.
3. Presionar **Connect**.
4. Seleccionar **Drivers**.
5. Seleccionar Python y la versión de PyMongo.
6. Copiar la cadena de conexión.

**Ejemplo:**

```text
mongodb+srv://<username>:<password>@cluster0.example.mongodb.net/
```

Reemplazar `<username>` y `<password>` por las credenciales del usuario de la base de datos.

## 4. Conectar Python con MongoDB Atlas

Crear un archivo llamado `connection.py`.

```python
from pymongo import MongoClient

uri = "mongodb+srv://<username>:<password>@cluster0.example.mongodb.net/"

client = MongoClient(uri)

# Listar bases de datos disponibles
for database in client.list_database_names():
    print(database)

client.close()
```

Ejecutar el archivo:

```bash
python connection.py
```

Si la conexión y los permisos son correctos, se mostrarán las bases de datos disponibles.

## 5. Verificar la conexión

También podemos utilizar el comando `ping` para comprobar la conectividad con MongoDB.

```python
from pymongo import MongoClient

client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("Conexión exitosa")
except Exception as e:
    print(f"Error de conexión: {e}")
finally:
    client.close()
```

> **Importante:** Crear una instancia de `MongoClient` no garantiza que la conexión se haya establecido correctamente. El comando `ping` permite comprobarla.

## 6. Proteger las credenciales

No se recomienda almacenar la cadena de conexión directamente en el código fuente.

Una alternativa es utilizar variables de entorno.

**Archivo `.env`:**

```dotenv
MONGODB_URI="mongodb+srv://<username>:<password>@cluster0.example.mongodb.net/"
```

Instalar la dependencia:

```bash
pip install python-dotenv
```

**Archivo `connection.py`:**

```python
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(os.environ["MONGODB_URI"])
```

Agregar el archivo `.env` al `.gitignore` para evitar publicar las credenciales en el repositorio.

## 7. Reutilizar MongoClient

Se recomienda utilizar una única instancia de `MongoClient` durante el ciclo de vida de la aplicación, por cada proceso.

PyMongo utiliza **Connection Pooling**, que permite administrar y reutilizar múltiples conexiones automáticamente.

### Incorrecto

Crear un cliente nuevo en cada consulta:

```python
def get_accounts():
    client = MongoClient(uri)

    accounts = list(client["bank"]["accounts"].find())

    client.close()

    return accounts
```

### Correcto

Crear el cliente una sola vez y reutilizarlo:

```python
client = MongoClient(uri)

db = client["bank"]

def get_accounts():
    return list(db["accounts"].find())

def get_account(account_id):
    return db["accounts"].find_one({
        "account_id": account_id
    })
```

### Flujo de conexión

```text
Aplicación Python
        │
        ├── Consulta 1
        ├── Consulta 2
        └── Consulta 3
                │
                ▼
       Único MongoClient
                │
                ▼
        Connection Pool
          │     │     │
          ▼     ▼     ▼
         MongoDB Atlas
```

**Ventajas:**

- Reduce la latencia de las consultas.
- Evita establecer conexiones innecesarias.
- Reduce el consumo de recursos.
- Permite reutilizar conexiones existentes.
- Mejora el rendimiento de la aplicación.

En aplicaciones como FastAPI, el cliente debe inicializarse al arrancar la aplicación y cerrarse cuando esta finalice, preferentemente mediante `lifespan`.

## 8. Resumen rápido

| Comando o concepto             | Función                                              |
| ------------------------------ | ---------------------------------------------------- |
| `pip install pymongo`          | Instala el driver                                    |
| `MongoClient(uri)`             | Crea el cliente de MongoDB                           |
| `mongodb+srv://`               | Formato de conexión mediante DNS SRV                 |
| `client.list_database_names()` | Lista las bases de datos disponibles                 |
| `client.admin.command("ping")` | Comprueba la conectividad                            |
| `client.close()`               | Cierra el cliente y sus conexiones                   |
| `Connection Pooling`           | Administra y reutiliza conexiones                    |
| `.env`                         | Almacena variables de configuración fuera del código |

## Para recordar

- **Instalación:** utilizar `pip install pymongo`.
- **Conexión:** obtener la URI desde MongoDB Atlas.
- **Cliente:** utilizar `MongoClient`.
- **Validación:** comprobar la conectividad mediante `ping`.
- **Seguridad:** no almacenar credenciales directamente en el código.
- **Rendimiento:** reutilizar una instancia de `MongoClient` por proceso.
- **Connection Pooling:** PyMongo administra las conexiones automáticamente.
- **Cierre:** cerrar el cliente al finalizar la aplicación, no después de cada consulta.

**Concepto clave:** Una instancia de `MongoClient` no representa una única conexión física, sino un cliente que administra un conjunto de conexiones reutilizables. Crear un cliente por cada petición aumenta la latencia y el consumo de recursos.

![alt text](image.png)

![alt text](image-1.png)