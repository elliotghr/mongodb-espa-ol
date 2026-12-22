# MongoDB con Python: Consultar documentos con PyMongo

PyMongo proporciona dos métodos principales para consultar documentos en MongoDB: `find_one()` y `find()`.

## 1. Conexión a MongoDB

Antes de realizar consultas, debemos establecer una conexión y seleccionar la base de datos y la colección.

```python
from pymongo import MongoClient

client = MongoClient("mongodb+srv://<connection_string>")

db = client["bank"]
accounts_collection = db["accounts"]
```

## 2. Consultar un documento (find_one)

El método `find_one()` devuelve un único documento que coincide con el filtro especificado.

**Sintaxis:**

```python
collection.find_one(filter)
```

**Ejemplo:** buscar una cuenta bancaria mediante su identificador `_id`.

```python
from bson import ObjectId
from pprint import pprint

document_to_find = {
    "_id": ObjectId("507f1f77bcf86cd799439011")
}

result = accounts_collection.find_one(document_to_find)

pprint(result)
```

**Comportamiento:**

- Si encuentra una coincidencia, devuelve un diccionario (`dict`).
- Si encuentra varias coincidencias, devuelve únicamente la primera.
- Si no encuentra coincidencias, devuelve `None`.

> **Importante:** Para consultar identificadores de tipo `ObjectId`, debemos importar la clase desde el paquete `bson`.

## 3. Consultar múltiples documentos (find)

El método `find()` devuelve un cursor que permite recorrer todos los documentos que coinciden con el filtro.

**Sintaxis:**

```python
collection.find(filter)
```

**Ejemplo:** buscar cuentas bancarias con un saldo mayor a 4700.

```python
documents_to_find = {
    "balance": {"$gt": 4700}
}

cursor = accounts_collection.find(documents_to_find)

for document in cursor:
    pprint(document)
```

**Consultar todos los documentos:**

```python
cursor = accounts_collection.find()
```

> **Importante:** `find()` devuelve un cursor, no una lista de documentos.

## 4. Contar los documentos encontrados

Podemos utilizar un contador mientras recorremos los resultados del cursor.

```python
cursor = accounts_collection.find(documents_to_find)

count = 0

for document in cursor:
    count += 1
    pprint(document)

print(f"Total de documentos: {count}")
```

Si únicamente necesitamos conocer la cantidad de documentos, podemos utilizar directamente `count_documents()`.

```python
count = accounts_collection.count_documents({
    "balance": {"$gt": 4700}
})

print(count)
```

## 5. Cerrar la conexión

Al finalizar las operaciones de un script, podemos cerrar la conexión mediante:

```python
client.close()
```

En aplicaciones web, se recomienda reutilizar la instancia de `MongoClient` en lugar de abrir y cerrar conexiones en cada consulta.

## 6. Diferencias entre find_one() y find()

| Característica | `find_one()` | `find()` |
|---|---|---|
| Resultado | Un documento | Múltiples documentos |
| Tipo de retorno | `dict` o `None` | Cursor |
| Sin coincidencias | `None` | Cursor vacío |
| Requiere iteración | No | Sí, para recorrer los resultados |
| Uso común | Buscar por `_id` | Buscar múltiples coincidencias |

## 7. Equivalencias entre mongosh y PyMongo

| MongoDB Shell | PyMongo |
|---|---|
| `findOne()` | `find_one()` |
| `find()` | `find()` |
| `countDocuments()` | `count_documents()` |
| `ObjectId()` | `bson.ObjectId()` |
| `null` | `None` |

## Para recordar

- **Consultar un documento:** `find_one(filter)`.
- **Consultar varios documentos:** `find(filter)`.
- **Consultar todos:** `find()`.
- **Contar documentos:** `count_documents(filter)`.
- **Filtros:** se representan mediante diccionarios de Python.
- **Operadores:** se utilizan los mismos operadores de MongoDB (`$gt`, `$lt`, `$in`, `$and`, `$or`, etc.).
- **Cursor:** permite recorrer los resultados mediante un ciclo `for`.

**Concepto clave:** `find_one()` devuelve directamente un documento, mientras que `find()` devuelve un cursor que permite recorrer todos los documentos que coinciden con una consulta.