# MongoDB con Python: Aggregation con $match y $group

Las etapas `$match` y `$group` permiten filtrar documentos, agruparlos y calcular estadísticas mediante el Aggregation Framework utilizando PyMongo.

## 1. Etapa $match

Filtra los documentos que cumplen determinadas condiciones y permite que únicamente estos continúen a la siguiente etapa del pipeline.

Utiliza la misma sintaxis de filtrado que `find()`.

**Ejemplo:** seleccionar cuentas bancarias con un saldo menor a 1000.

```python
select_by_balance = {
    "$match": {
        "balance": {"$lt": 1000}
    }
}
```

El operador `$lt` (Less Than) selecciona valores menores al valor especificado.

> **Buena práctica:** colocar `$match` lo antes posible en el pipeline para reducir la cantidad de documentos procesados y aprovechar los índices cuando sea posible.

## 2. Etapa $group

Agrupa documentos según una clave de agrupación y devuelve un documento por cada valor distinto de dicha clave.

**Sintaxis:**

```python
{
    "$group": {
        "_id": "$campo",
        "nuevo_campo": {"$acumulador": "$campo"}
    }
}
```

**Ejemplo:** agrupar cuentas bancarias por tipo y calcular su saldo promedio.

```python
group_by_account_type = {
    "$group": {
        "_id": "$account_type",
        "average_balance": {"$avg": "$balance"}
    }
}
```

**Componentes:**

- `_id`: define la clave de agrupación.
- `"$account_type"`: referencia al valor del campo account_type.
- `average_balance`: nombre del campo calculado.
- `$avg`: acumulador que calcula el promedio.
- `"$balance"`: campo utilizado para calcular el promedio.

## 3. Acumuladores (Accumulators)

Los acumuladores permiten realizar cálculos sobre los documentos pertenecientes a cada grupo.

| Acumulador  | Función                               |
| ----------- | ------------------------------------- |
| `$avg`      | Calcula el promedio                   |
| `$sum`      | Suma valores                          |
| `$count`    | Cuenta documentos                     |
| `$min`      | Obtiene el valor mínimo               |
| `$max`      | Obtiene el valor máximo               |
| `$push`     | Almacena valores en un arreglo        |
| `$addToSet` | Almacena valores únicos en un arreglo |

**Ejemplos:**

```python
"average_balance": {"$avg": "$balance"}
"total_balance": {"$sum": "$balance"}
"total_accounts": {"$sum": 1}
"minimum_balance": {"$min": "$balance"}
"maximum_balance": {"$max": "$balance"}
```

## 4. Crear un Aggregation Pipeline

**Objetivo:**

1. Obtener cuentas con saldo menor a 1000.
2. Agrupar las cuentas por tipo (`checking` o `savings`).
3. Calcular el saldo promedio de cada tipo de cuenta.

### Definir las etapas

```python
select_by_balance = {
    "$match": {
        "balance": {"$lt": 1000}
    }
}

group_by_account_type = {
    "$group": {
        "_id": "$account_type",
        "average_balance": {"$avg": "$balance"}
    }
}
```

### Construir el pipeline

Las etapas se almacenan en una lista de Python.

```python
pipeline = [
    select_by_balance,
    group_by_account_type
]
```

### Ejecutar el pipeline

```python
results = accounts_collection.aggregate(pipeline)

for document in results:
    print(document)
```

El método `aggregate()` devuelve un cursor con los resultados.

## 5. Código completo con PyMongo

```python
import os

from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.environ["MONGODB_URI"])

db = client["bank"]
accounts_collection = db["accounts"]

# Etapa 1: Filtrar cuentas
select_by_balance = {
    "$match": {
        "balance": {"$lt": 1000}
    }
}

# Etapa 2: Agrupar y calcular promedio
group_by_account_type = {
    "$group": {
        "_id": "$account_type",
        "average_balance": {"$avg": "$balance"}
    }
}

# Construir pipeline
pipeline = [
    select_by_balance,
    group_by_account_type
]

# Ejecutar agregación
results = accounts_collection.aggregate(pipeline)

# Mostrar resultados
for document in results:
    print(document)

client.close()
```

**Resultado aproximado del curso:**

```json
[
  {
    "_id": "savings",
    "average_balance": 504
  },
  {
    "_id": "checking",
    "average_balance": 378
  }
]
```

Estos promedios corresponden únicamente a las cuentas con saldo menor a 1000, no a todas las cuentas de la colección.

## 6. Flujo de ejecución

```text
Colección accounts
         │
         ▼
      $match
   balance < 1000
         │
         ▼
      $group
 Agrupar por account_type
 Calcular promedio ($avg)
         │
         ▼
 Cursor de resultados
         │
         ▼
    ┌───────────────┐
    │ savings:  504 │
    │ checking: 378 │
    └───────────────┘
```

## 7. Agregar múltiples acumuladores

Podemos calcular diferentes estadísticas dentro de una misma etapa `$group`.

```python
pipeline = [
    {
        "$match": {
            "balance": {"$lt": 1000}
        }
    },
    {
        "$group": {
            "_id": "$account_type",
            "average_balance": {"$avg": "$balance"},
            "total_balance": {"$sum": "$balance"},
            "total_accounts": {"$sum": 1},
            "minimum_balance": {"$min": "$balance"},
            "maximum_balance": {"$max": "$balance"}
        }
    }
]

for document in accounts_collection.aggregate(pipeline):
    print(document)
```

Esto permite obtener múltiples estadísticas por cada tipo de cuenta en una sola agregación.

## 8. Equivalencia con SQL

**SQL:**

```sql
SELECT
    account_type,
    AVG(balance) AS average_balance
FROM accounts
WHERE balance < 1000
GROUP BY account_type;
```

**PyMongo:**

```python
accounts_collection.aggregate([
    {"$match": {"balance": {"$lt": 1000}}},
    {
        "$group": {
            "_id": "$account_type",
            "average_balance": {"$avg": "$balance"}
        }
    }
])
```

| SQL        | MongoDB   |
| ---------- | --------- |
| `WHERE`    | `$match`  |
| `GROUP BY` | `$group`  |
| `AVG()`    | `$avg`    |
| `SUM()`    | `$sum`    |
| `COUNT(*)` | `$sum: 1` |
| `MIN()`    | `$min`    |
| `MAX()`    | `$max`    |

## 9. Resumen rápido

| Expresión                        | Función                            |
| -------------------------------- | ---------------------------------- |
| `{"$match": {...}}`              | Filtrar documentos                 |
| `{"$lt": 1000}`                  | Seleccionar valores menores a 1000 |
| `{"$group": {...}}`              | Agrupar documentos                 |
| `"_id": "$account_type"`         | Agrupar por tipo de cuenta         |
| `{"$avg": "$balance"}`           | Calcular saldo promedio            |
| `pipeline = [...]`               | Definir la secuencia de etapas     |
| `collection.aggregate(pipeline)` | Ejecutar la agregación             |
| `for document in results`        | Recorrer el cursor                 |

## Para recordar

- **$match:** filtra los documentos.
- **$group:** agrupa documentos según una clave.
- **\_id:** determina el criterio de agrupación.
- **$avg:** calcula el promedio de los valores numéricos.
- **Acumuladores:** permiten calcular estadísticas por grupo.
- **Pipeline:** lista de diccionarios que representan etapas.
- **aggregate():** ejecuta el pipeline y devuelve un cursor.
- **Rendimiento:** colocar `$match` al inicio cuando sea posible.
- **Orden:** `$group` no garantiza el orden de los resultados.
- **Persistencia:** estas etapas no modifican los documentos originales.

**Concepto clave:** `$match` determina qué documentos serán procesados, mientras que `$group` permite agruparlos y calcular estadísticas directamente en MongoDB, sin necesidad de realizar estos cálculos manualmente desde Python.
