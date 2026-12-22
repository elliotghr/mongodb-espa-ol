# MongoDB con Python: Actualizar documentos con PyMongo

PyMongo proporciona dos métodos para actualizar documentos en MongoDB: `update_one()` y `update_many()`.

## 1. Actualizar un documento (update_one)

El método `update_one()` permite actualizar un único documento que coincida con un filtro.

**Sintaxis:**

```python
collection.update_one(filter, update)
```

**Parámetros:**

- **filter:** criterios para seleccionar el documento.
- **update:** modificaciones que se aplicarán al documento.

**Ejemplo:** incrementar el saldo de una cuenta bancaria en $100.

```python
from bson import ObjectId

document_to_update = {
    "_id": ObjectId("507f1f77bcf86cd799439011")
}

add_to_balance = {
    "$inc": {"balance": 100}
}

result = accounts_collection.update_one(
    document_to_update,
    add_to_balance
)

print(result.modified_count)
```

Si varios documentos coinciden con el filtro, únicamente se actualiza el primero.

## 2. Operador $inc

El operador `$inc` (_Increment_) permite incrementar o disminuir el valor numérico de un campo.

**Incrementar el saldo:**

```python
{"$inc": {"balance": 100}}
```

**Disminuir el saldo:**

```python
{"$inc": {"balance": -100}}
```

> **Importante:** `$inc` modifica el valor existente de forma atómica dentro del documento, sin necesidad de consultarlo previamente.

## 3. Actualizar múltiples documentos (update_many)

El método `update_many()` permite actualizar todos los documentos que coincidan con un filtro en una sola operación.

**Sintaxis:**

```python
collection.update_many(filter, update)
```

**Ejemplo:** establecer un saldo mínimo de $100 para todas las cuentas de ahorro.

```python
select_accounts = {
    "account_type": "savings"
}

set_field = {
    "$set": {"minimum_balance": 100}
}

result = accounts_collection.update_many(
    select_accounts,
    set_field
)

print(result.matched_count)
print(result.modified_count)
```

## 4. Operador $set

El operador `$set` permite agregar nuevos campos o reemplazar el valor de campos existentes.

```python
{"$set": {"minimum_balance": 100}}
```

**Comportamiento:**

- Si el campo no existe, lo crea.
- Si el campo existe, reemplaza su valor.
- Los demás campos del documento permanecen sin cambios.

## 5. Verificar el resultado de una actualización

Los métodos `update_one()` y `update_many()` devuelven un objeto de tipo `UpdateResult`.

| Propiedad        | Descripción                                        |
| ---------------- | -------------------------------------------------- |
| `acknowledged`   | Indica si la escritura fue reconocida              |
| `matched_count`  | Cantidad de documentos que coinciden con el filtro |
| `modified_count` | Cantidad de documentos modificados                 |

**Ejemplo:**

```python
print(f"Encontrados: {result.matched_count}")
print(f"Modificados: {result.modified_count}")
```

> **Importante:** `matched_count` y `modified_count` pueden ser diferentes. Si un documento ya contiene el valor que se desea establecer, coincide con el filtro, pero no se modifica.

También podemos utilizar `find_one()` para comprobar los cambios.

```python
from pprint import pprint

pprint(accounts_collection.find_one(select_accounts))
```

## 6. Diferencias entre update_one() y update_many()

| Característica          | `update_one()` | `update_many()`         |
| ----------------------- | -------------- | ----------------------- |
| Documentos actualizados | Máximo uno     | Todos los que coincidan |
| Tipo de retorno         | `UpdateResult` | `UpdateResult`          |
| Requiere filtro         | Sí             | Sí                      |
| Requiere actualización  | Sí             | Sí                      |

## 7. Equivalencias entre mongosh y PyMongo

| MongoDB Shell   | PyMongo          |
| --------------- | ---------------- |
| `updateOne()`   | `update_one()`   |
| `updateMany()`  | `update_many()`  |
| `matchedCount`  | `matched_count`  |
| `modifiedCount` | `modified_count` |
| `$inc`          | `$inc`           |
| `$set`          | `$set`           |

## Para recordar

- **Actualizar un documento:** `update_one(filter, update)`.
- **Actualizar múltiples documentos:** `update_many(filter, update)`.
- **Incrementar o disminuir valores:** `$inc`.
- **Agregar campos o reemplazar valores:** `$set`.
- **Documentos encontrados:** `matched_count`.
- **Documentos modificados:** `modified_count`.
- **Precaución:** `update_many({}, update)` aplica la actualización a todos los documentos de la colección.
- **Buena práctica:** verificar los documentos con `find()` antes de realizar actualizaciones masivas.

**Concepto clave:** `update_one()` modifica un único documento, mientras que `update_many()` modifica todos los documentos que coincidan con el filtro. `$inc` modifica valores numéricos de forma relativa y `$set` establece valores específicos.
