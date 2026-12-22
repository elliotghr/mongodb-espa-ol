# MongoDB con Python: Introducción a los Drivers

Un **driver** es un conjunto de bibliotecas que permite a una aplicación conectarse e interactuar con una base de datos.

Los drivers actúan como intermediarios (*middleware*) entre la aplicación y MongoDB.

## 1. Funcionamiento de un driver

```text
Aplicación Python
       ↕
Driver (PyMongo)
       ↕
Base de datos MongoDB
```

El driver se encarga de establecer la conexión, ejecutar operaciones y devolver los resultados a la aplicación.

## 2. Drivers oficiales de MongoDB para Python

| Driver | Tipo de aplicación |
|---|---|
| PyMongo | Síncrona y asíncrona |
| Motor | Asíncrona (en desuso) |

> **Actualización respecto al video:** PyMongo actualmente cuenta con una API asíncrona nativa. MongoDB recomienda migrar de Motor a PyMongo Async.

## 3. Funciones principales de un driver

- Establecer conexiones seguras con MongoDB.
- Ejecutar operaciones CRUD.
- Convertir automáticamente datos entre Python y BSON.
- Administrar conexiones mediante Connection Pooling.
- Configurar opciones de seguridad y autenticación.
- Gestionar transacciones.
- Configurar el comportamiento de las operaciones de lectura y escritura.

## 4. Instalación de PyMongo

```bash
pip install pymongo
```

### Ejemplo básico de conexión

```python
from pymongo import MongoClient

client = MongoClient("<connection_string>")

db = client["bank"]
collection = db["accounts"]

document = collection.find_one()

print(document)

client.close()
```

### Conexión asíncrona con PyMongo

```python
from pymongo import AsyncMongoClient

client = AsyncMongoClient("<connection_string>")

db = client["bank"]
collection = db["accounts"]

# Dentro de una función async
document = await collection.find_one()
```

La API asíncrona es especialmente útil en aplicaciones desarrolladas con FastAPI.

## 5. Opciones de configuración

Los drivers permiten configurar diferentes aspectos de la conexión y las operaciones.

| Opción | Descripción |
|---|---|
| Authentication | Autenticación de usuarios |
| TLS | Cifrado de las conexiones |
| Write Concern | Nivel de confirmación de las escrituras |
| Read Concern | Nivel de consistencia y aislamiento de las lecturas |
| Read Preference | Preferencia del servidor para las lecturas |
| Connection Pooling | Administración y reutilización de conexiones |
| Timeout | Límites de tiempo de las operaciones |

## 6. Driver vs. ODM

Un **ODM (Object-Document Mapper)** es una capa de abstracción que permite representar documentos de MongoDB mediante clases y modelos.

| Característica | Driver | ODM |
|---|---|---|
| Ejemplo | PyMongo | Beanie |
| Nivel de abstracción | Bajo | Alto |
| Acceso a MongoDB | Directo | Mediante modelos |
| Control de operaciones | Mayor | Depende del ODM |
| Validación de modelos | Manual o externa | Generalmente integrada |

## 7. Ventajas de utilizar drivers oficiales

- Compatibilidad con las funcionalidades de MongoDB.
- Actualizaciones y mantenimiento oficial.
- Mayor control sobre las operaciones.
- Buenas prácticas del lenguaje de programación.
- Documentación y soporte oficial.
- Facilidad para actualizar versiones.

## 8. Documentación oficial

- MongoDB Python Driver: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/
- PyMongo API Reference: https://pymongo.readthedocs.io/

## Para recordar

- **Driver:** intermediario entre la aplicación y la base de datos.
- **PyMongo:** driver oficial de MongoDB para Python.
- **MongoClient:** cliente para operaciones síncronas.
- **AsyncMongoClient:** cliente para operaciones asíncronas.
- **Motor:** driver asíncrono sustituido progresivamente por PyMongo Async.
- **ODM:** capa adicional de abstracción para trabajar con documentos mediante modelos.
- **Buena práctica:** utilizar drivers oficiales y reutilizar las instancias del cliente.

**Concepto clave:** Los drivers permiten que una aplicación interactúe con MongoDB sin tener que implementar directamente los protocolos de comunicación, la administración de conexiones ni la conversión de datos entre Python y BSON.