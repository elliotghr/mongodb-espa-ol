# MongoDB: Representación de documentos BSON en Python

MongoDB utiliza **BSON (Binary JSON)** como formato para almacenar, organizar y transmitir datos.

BSON amplía las capacidades de JSON, permitiendo utilizar tipos de datos adicionales y facilitando su procesamiento.

## 1. BSON y PyMongo

**PyMongo** es el driver oficial de MongoDB para Python.

Los documentos BSON se representan mediante diccionarios (`dict`) en Python.

PyMongo convierte automáticamente los tipos de datos de Python a BSON y viceversa, sin necesidad de realizar conversiones manuales para la mayoría de los tipos.

## 2. Representar documentos en Python

**Ejemplo:** documento con información de una cuenta bancaria.

```python
new_document = {
    "account_holder": "John Doe",
    "account_type": "Savings",
    "years_active": 5,
    "transfers_complete": [100, 250, 500],
    "address": {
        "city": "Mexico City",
        "country": "Mexico"
    }
}
```

En este documento se utilizan diferentes tipos de datos:

- **String (`str`):** nombre y tipo de cuenta.
- **Integer (`int`):** años de actividad.
- **List (`list`):** arreglo de transferencias.
- **Dictionary (`dict`):** documento anidado con la dirección.

Para insertar el documento:

```python
collection.insert_one(new_document)
```

PyMongo realiza automáticamente la conversión a BSON.

## 3. Identificador único (ObjectId)

Cada documento de MongoDB debe tener un campo `_id` que funciona como clave primaria.

Si no se proporciona, PyMongo genera automáticamente un `ObjectId` al insertar el documento.

**Ejemplo:**

```python
from bson import ObjectId

document = collection.find_one({
    "_id": ObjectId("507f1f77bcf86cd799439011")
})
```

> **Importante:** Un `ObjectId` no es una cadena de texto. Para consultar un identificador de este tipo, debemos convertirlo utilizando la clase `ObjectId`.

## 4. Tipos de datos nativos de Python

PyMongo convierte automáticamente los siguientes tipos de datos:

| Python | BSON |
|---|---|
| `str` | String |
| `int` | Int32 o Int64 |
| `float` | Double |
| `bool` | Boolean |
| `list` | Array |
| `dict` | Document |
| `datetime` | Date |
| `None` | Null |
| `bytes` | Binary |

## 5. Tipos de datos especiales (paquete bson)

Algunos tipos de BSON cuentan con clases específicas dentro del paquete `bson`, incluido en PyMongo.

```python
from bson import ObjectId, Int64, Decimal128, Regex
```

| Clase | Descripción |
|---|---|
| `ObjectId` | Identificador único de 12 bytes |
| `Int64` | Entero de 64 bits |
| `Decimal128` | Número decimal de alta precisión |
| `Regex` | Expresión regular |

**Ejemplo:**

```python
from bson import ObjectId, Int64, Decimal128, Regex

document = {
    "_id": ObjectId(),
    "balance": Decimal128("1500.50"),
    "transactions": Int64(1000),
    "pattern": Regex("^MongoDB", "i")
}
```

> **Importante:** No es necesario instalar `bson` por separado, ya que está incluido en PyMongo.

## 6. Resumen rápido

| Concepto | Descripción |
|---|---|
| BSON | Formato binario utilizado por MongoDB |
| JSON | Formato de intercambio de datos basado en texto |
| PyMongo | Driver oficial de MongoDB para Python |
| `dict` | Representación de un documento en Python |
| `ObjectId` | Identificador generado automáticamente |
| `bson` | Paquete para trabajar con tipos específicos de BSON |
| Embedded Document | Documento anidado dentro de otro documento |

## Para recordar

- **Documentos:** se representan mediante diccionarios.
- **Arreglos:** se representan mediante listas.
- **Subdocumentos:** se representan mediante diccionarios anidados.
- **Conversión:** PyMongo convierte automáticamente los tipos de datos entre Python y BSON.
- **Identificadores:** utilizar `ObjectId` cuando corresponda.
- **Tipos especiales:** utilizar las clases del paquete `bson`.
- **Seguridad:** BSON por sí solo no evita los ataques de inyección; es necesario validar los datos de entrada.

**Concepto clave:** PyMongo permite trabajar con los tipos de datos nativos de Python sin necesidad de manipular BSON directamente, utilizando el paquete `bson` cuando se requieren tipos específicos de MongoDB.