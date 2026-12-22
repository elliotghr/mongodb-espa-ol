# MongoDB con Python: Eliminar documentos con PyMongo

PyMongo proporciona dos métodos para eliminar documentos de una colección: `delete_one()` y `delete_many()`.

Ambos métodos utilizan un filtro para determinar qué documentos se eliminarán.

## 1. Eliminar un documento (delete_one)

El método `delete_one()` elimina un único documento que coincida con el filtro especificado.

**Sintaxis:**

```python
collection.delete_one(filter)
```

**Ejemplo:** eliminar una cuenta bancaria mediante su identificador `_id`.

```python
from bson import ObjectId

document_to_delete = {
    "_id": ObjectId("507f1f77bcf86cd799439011")
}

result = accounts_collection.delete_one(document_to_delete)

print(result.deleted_count)
```

**Comportamiento:**

- Si encuentra una coincidencia, elimina el documento.
- Si encuentra varias coincidencias, elimina únicamente la primera.
- Si no encuentra coincidencias, no elimina ningún documento.

## 2. Eliminar múltiples documentos (delete_many)

El método `delete_many()` elimina todos los documentos que coincidan con el filtro especificado.

**Sintaxis:**

```python
collection.delete_many(filter)
```

**Ejemplo:** eliminar todas las cuentas bancarias con un saldo menor a $2000.

```python
documents_to_delete = {
    "balance": {"$lt": 2000}
}

result = accounts_collection.delete_many(documents_to_delete)

print(f"Documentos eliminados: {result.deleted_count}")
```

En este ejemplo, utilizamos el operador `$lt` (_Less Than_) para seleccionar los documentos cuyo saldo sea menor a 2000.

## 3. Verificar el resultado (DeleteResult)

Ambos métodos devuelven un objeto de tipo `DeleteResult`, que proporciona información sobre la operación.

| Propiedad       | Descripción                                           |
| --------------- | ----------------------------------------------------- |
| `acknowledged`  | Indica si la operación fue reconocida por el servidor |
| `deleted_count` | Cantidad de documentos eliminados                     |

**Ejemplo:**

```python
result = accounts_collection.delete_many({
    "balance": {"$lt": 2000}
})

print(f"Operación reconocida: {result.acknowledged}")
print(f"Documentos eliminados: {result.deleted_count}")
```

Si ningún documento coincide con el filtro, `deleted_count` devuelve `0`.

## 4. Eliminar documentos con filtros vacíos

Un filtro vacío `{}` coincide con todos los documentos de la colección.

**Eliminar un documento:**

```python
accounts_collection.delete_one({})
```

Elimina un único documento de la colección, sin garantizar cuál será seleccionado.

**Eliminar todos los documentos:**

```python
accounts_collection.delete_many({})
```

> **Advertencia:** `delete_many({})` elimina todos los documentos de la colección, pero conserva la colección y sus índices.

## 5. Verificar antes de eliminar

Como buena práctica, podemos utilizar `find()` o `count_documents()` para comprobar qué documentos serán eliminados.

```python
filter_query = {
    "balance": {"$lt": 2000}
}

# Consultar documentos
for document in accounts_collection.find(filter_query):
    print(document)

# Contar coincidencias
count = accounts_collection.count_documents(filter_query)

print(f"Documentos por eliminar: {count}")

# Ejecutar eliminación después de verificar
result = accounts_collection.delete_many(filter_query)

print(f"Documentos eliminados: {result.deleted_count}")
```

## 6. Diferencias entre delete_one() y delete_many()

| Característica        | `delete_one()`       | `delete_many()`              |
| --------------------- | -------------------- | ---------------------------- |
| Documentos eliminados | Máximo uno           | Todos los que coincidan      |
| Tipo de retorno       | `DeleteResult`       | `DeleteResult`               |
| Sin coincidencias     | `deleted_count = 0`  | `deleted_count = 0`          |
| Filtro vacío `{}`     | Elimina un documento | Elimina todos los documentos |

## 7. Equivalencias entre mongosh y PyMongo

| MongoDB Shell  | PyMongo         |
| -------------- | --------------- |
| `deleteOne()`  | `delete_one()`  |
| `deleteMany()` | `delete_many()` |
| `deletedCount` | `deleted_count` |
| `acknowledged` | `acknowledged`  |

## Para recordar

- **Eliminar un documento:** `delete_one(filter)`.
- **Eliminar múltiples documentos:** `delete_many(filter)`.
- **Documentos eliminados:** `result.deleted_count`.
- **Tipo de retorno:** `DeleteResult`.
- **Operadores compatibles:** `$eq`, `$gt`, `$lt`, `$in`, `$and`, `$or`, entre otros.
- **Precaución:** `delete_many({})` elimina todos los documentos.
- **Buena práctica:** verificar el filtro antes de ejecutar una eliminación.

**Concepto clave:** `delete_one()` elimina un único documento, mientras que `delete_many()` elimina todos los documentos que coincidan con el filtro. Ambos devuelven un objeto `DeleteResult` que permite conocer el resultado de la operación.
