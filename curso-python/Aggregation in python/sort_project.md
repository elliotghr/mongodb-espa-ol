# MongoDB con Python: Aggregation con $sort y $project

Las etapas `$sort` y `$project` permiten ordenar documentos, seleccionar campos y calcular nuevos valores dentro de un Aggregation Pipeline utilizando PyMongo.

## 1. Etapa $sort

Ordena los documentos recibidos y los envía ordenados a la siguiente etapa del pipeline.

**Sintaxis:**

```python
{"$sort": {"campo": orden}}
```

| Valor | Descripción                       |
| ----- | --------------------------------- |
| `1`   | Orden ascendente (menor a mayor)  |
| `-1`  | Orden descendente (mayor a menor) |

**Ejemplo:** ordenar cuentas bancarias de mayor a menor saldo.

```python
organize_by_original_balance = {
    "$sort": {
        "balance": -1
    }
}
```

## 2. Etapa $project

Determina la estructura de los documentos resultantes.

Permite:

- Incluir campos existentes.
- Excluir campos.
- Crear nuevos campos calculados.
- Transformar valores existentes.

| Valor      | Función                          |
| ---------- | -------------------------------- |
| `1`        | Incluir campo                    |
| `0`        | Excluir campo                    |
| `"$campo"` | Referenciar el valor de un campo |
| Expresión  | Calcular un nuevo valor          |

**Ejemplo:**

```python
return_specified_fields = {
    "$project": {
        "_id": 0,
        "account_type": 1,
        "balance": 1
    }
}
```

> **Buena práctica:** generalmente se coloca `$project` al final del pipeline para definir los campos que serán devueltos al cliente.

## 3. Operador de expresión $divide

Permite dividir dos valores numéricos.

**Sintaxis:**

```python
{"$divide": [dividendo, divisor]}
```

**Ejemplo:** convertir un saldo de dólares estadounidenses (USD) a libras esterlinas (GBP).

```python
conversion_rate = 1.3

{
    "$divide": ["$balance", conversion_rate]
}
```

Para este ejercicio se utiliza una tasa de conversión fija:

```text
1 GBP = 1.3 USD

GBP = USD / 1.3
```

La tasa es ilustrativa y corresponde al ejemplo del curso, no a una cotización actual.

## 4. Crear un Aggregation Pipeline

**Objetivo:**

1. Obtener cuentas corrientes (`checking`).
2. Filtrar cuentas con saldo mayor a 1500 USD.
3. Ordenar las cuentas de mayor a menor saldo.
4. Calcular el saldo equivalente en GBP.
5. Devolver únicamente los campos `account_type`, `balance` y `gbp_balance`.

### Etapa 1: $match

Filtrar los documentos que cumplen las condiciones.

```python
select_accounts = {
    "$match": {
        "account_type": "checking",
        "balance": {"$gt": 1500}
    }
}
```

### Etapa 2: $sort

Ordenar los documentos por saldo de manera descendente.

```python
organize_by_original_balance = {
    "$sort": {
        "balance": -1
    }
}
```

### Etapa 3: $project

Seleccionar los campos y calcular el saldo en GBP.

```python
conversion_rate = 1.3

return_specified_fields = {
    "$project": {
        "_id": 0,
        "account_type": 1,
        "balance": 1,
        "gbp_balance": {
            "$divide": ["$balance", conversion_rate]
        }
    }
}
```

### Construir el pipeline

```python
pipeline = [
    select_accounts,
    organize_by_original_balance,
    return_specified_fields
]
```

### Ejecutar el pipeline

```python
results = accounts_collection.aggregate(pipeline)

for document in results:
    print(document)
```

## 5. Código completo con PyMongo

```python
import os

from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.environ["MONGODB_URI"])

db = client["bank"]
accounts_collection = db["accounts"]

conversion_rate = 1.3

# Etapa 1: Filtrar documentos
select_accounts = {
    "$match": {
        "account_type": "checking",
        "balance": {"$gt": 1500}
    }
}

# Etapa 2: Ordenar documentos
organize_by_original_balance = {
    "$sort": {
        "balance": -1
    }
}

# Etapa 3: Seleccionar y calcular campos
return_specified_fields = {
    "$project": {
        "_id": 0,
        "account_type": 1,
        "balance": 1,
        "gbp_balance": {
            "$divide": ["$balance", conversion_rate]
        }
    }
}

# Construir pipeline
pipeline = [
    select_accounts,
    organize_by_original_balance,
    return_specified_fields
]

# Ejecutar agregación
results = accounts_collection.aggregate(pipeline)

# Mostrar resultados
for document in results:
    print(document)

client.close()
```

**Resultado ilustrativo:**

```json
[
  {
    "account_type": "checking",
    "balance": 5200,
    "gbp_balance": 4000.0
  },
  {
    "account_type": "checking",
    "balance": 3900,
    "gbp_balance": 3000.0
  },
  {
    "account_type": "checking",
    "balance": 2600,
    "gbp_balance": 2000.0
  }
]
```

## 6. Flujo de ejecución

```text
Colección accounts
         │
         ▼
      $match
 account_type = checking
     balance > 1500
         │
         ▼
       $sort
 Ordenar saldo descendente
         │
         ▼
      $project
 Seleccionar campos
 Calcular gbp_balance
         │
         ▼
  Cursor de resultados
```

## 7. Redondear valores calculados

Podemos combinar `$divide` con `$round` para devolver el saldo convertido con dos decimales.

```python
return_specified_fields = {
    "$project": {
        "_id": 0,
        "account_type": 1,
        "balance": 1,
        "gbp_balance": {
            "$round": [
                {"$divide": ["$balance", conversion_rate]},
                2
            ]
        }
    }
}
```

| Operador  | Función                    |
| --------- | -------------------------- |
| `$divide` | Divide dos valores         |
| `$round`  | Redondea un valor numérico |
| `2`       | Cantidad de decimales      |

**Nota:** para aplicaciones financieras reales, se recomienda utilizar `Decimal128` para los importes y las tasas de conversión, evitando problemas de precisión con números de punto flotante.

## 8. Equivalencia con SQL

**SQL:**

```sql
SELECT
    account_type,
    balance,
    balance / 1.3 AS gbp_balance
FROM accounts
WHERE account_type = 'checking'
    AND balance > 1500
ORDER BY balance DESC;
```

| SQL        | MongoDB                    |
| ---------- | -------------------------- |
| `WHERE`    | `$match`                   |
| `ORDER BY` | `$sort`                    |
| `ASC`      | `1`                        |
| `DESC`     | `-1`                       |
| `SELECT`   | `$project`                 |
| `/`        | `$divide`                  |
| `ROUND()`  | `$round`                   |
| `AS`       | Nombre del campo calculado |

## 9. Operadores aritméticos de agregación

| Operador    | Función         | Ejemplo                            |
| ----------- | --------------- | ---------------------------------- |
| `$add`      | Sumar           | `{"$add": ["$balance", 100]}`      |
| `$subtract` | Restar          | `{"$subtract": ["$balance", 100]}` |
| `$multiply` | Multiplicar     | `{"$multiply": ["$balance", 2]}`   |
| `$divide`   | Dividir         | `{"$divide": ["$balance", 1.3]}`   |
| `$mod`      | Obtener residuo | `{"$mod": ["$balance", 2]}`        |
| `$round`    | Redondear       | `{"$round": ["$balance", 2]}`      |

## 10. Resumen rápido

| Expresión                        | Función                            |
| -------------------------------- | ---------------------------------- |
| `{"$match": {...}}`              | Filtrar documentos                 |
| `{"$gt": 1500}`                  | Seleccionar valores mayores a 1500 |
| `{"$sort": {"balance": -1}}`     | Ordenar de mayor a menor           |
| `{"$project": {...}}`            | Seleccionar y transformar campos   |
| `{"$divide": ["$balance", 1.3]}` | Calcular saldo convertido          |
| `"_id": 0`                       | Excluir identificador              |
| `collection.aggregate(pipeline)` | Ejecutar agregación                |

## Para recordar

- **$match:** filtra documentos.
- **$sort:** ordena documentos.
- **$project:** define la estructura del resultado.
- **$divide:** divide valores numéricos.
- **$round:** redondea valores num
