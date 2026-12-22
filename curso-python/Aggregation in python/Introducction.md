# MongoDB con Python: Aggregation Framework con PyMongo

El **Aggregation Framework** permite construir consultas avanzadas mediante múltiples etapas de procesamiento, facilitando el análisis, cálculo y transformación de documentos directamente en MongoDB.

## 1. ¿Cuándo utilizar find() o aggregate()?

| Método        | Cuándo utilizarlo                                                 |
| ------------- | ----------------------------------------------------------------- |
| `find()`      | Consultas simples que no requieren procesamiento adicional        |
| `aggregate()` | Consultas que requieren agrupaciones, cálculos o transformaciones |

**Ejemplos de uso de aggregate():**

- Calcular saldos promedio.
- Agrupar cuentas bancarias por tipo.
- Generar estadísticas mensuales.
- Crear campos calculados.
- Transformar cadenas de texto.
- Generar reportes.

## 2. Aggregation Pipeline en Python

Un pipeline se representa mediante una lista de diccionarios en Python.

Cada diccionario representa una etapa de agregación.

**Sintaxis:**

```python
pipeline = [
    {"$stage1": {...}},
    {"$stage2": {...}},
    {"$stage3": {...}}
]

cursor = collection.aggregate(pipeline)
```

### Flujo de ejecución

```text
Colección MongoDB
        │
        ▼
     $match
 Filtrar documentos
        │
        ▼
    $project
Transformar y seleccionar
        │
        ▼
  Cursor de resultados
```

La salida de cada etapa se convierte en la entrada de la siguiente.

## 3. Componentes de una agregación

### Etapas (Stages)

Son las operaciones individuales que conforman el pipeline.

| Etapa      | Función                          |
| ---------- | -------------------------------- |
| `$match`   | Filtrar documentos               |
| `$group`   | Agrupar documentos               |
| `$sort`    | Ordenar documentos               |
| `$project` | Seleccionar y transformar campos |
| `$set`     | Agregar o modificar campos       |
| `$limit`   | Limitar documentos               |
| `$count`   | Contar documentos                |
| `$out`     | Almacenar resultados             |

### Operadores de expresión (Expression Operators)

Funcionan de manera similar a funciones que reciben argumentos y devuelven un resultado.

| Operador    | Función                      |
| ----------- | ---------------------------- |
| `$toUpper`  | Convertir texto a mayúsculas |
| `$toLower`  | Convertir texto a minúsculas |
| `$concat`   | Concatenar cadenas           |
| `$multiply` | Multiplicar valores          |
| `$add`      | Sumar valores                |
| `$round`    | Redondear valores            |
| `$month`    | Obtener el mes de una fecha  |
| `$year`     | Obtener el año de una fecha  |

## 4. Ejemplo práctico con PyMongo

Supongamos que tenemos una colección `accounts` con documentos como el siguiente:

```json
{
  "account_id": "ACC001",
  "account_holder": "John Doe",
  "account_type": "savings",
  "balance": 2500,
  "transfers_complete": []
}
```

**Objetivo:**

1. Obtener cuentas de ahorro (`savings`).
2. Filtrar cuentas con saldo mayor a 1000.
3. Convertir el nombre del titular y el tipo de cuenta a mayúsculas.
4. Devolver únicamente el saldo, tipo de cuenta y titular.

### Etapa 1: $match

Filtrar los documentos que cumplen las condiciones.

```python
{
    "$match": {
        "account_type": "savings",
        "balance": {"$gt": 1000}
    }
}
```

### Etapa 2: $project

Seleccionar los campos y transformar sus valores mediante `$toUpper`.

```python
{
    "$project": {
        "_id": 0,
        "balance": 1,
        "account_holder": {
            "$toUpper": "$account_holder"
        },
        "account_type": {
            "$toUpper": "$account_type"
        }
    }
}
```

## 5. Pipeline completo

```python
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.environ["MONGODB_URI"])

db = client["bank"]
collection = db["accounts"]

pipeline = [
    {
        "$match": {
            "account_type": "savings",
            "balance": {"$gt": 1000}
        }
    },
    {
        "$project": {
            "_id": 0,
            "balance": 1,
            "account_holder": {
                "$toUpper": "$account_holder"
            },
            "account_type": {
                "$toUpper": "$account_type"
            }
        }
    }
]

cursor = collection.aggregate(pipeline)

for document in cursor:
    print(document)

client.close()
```

**Resultado ilustrativo:**

```json
{
  "account_holder": "JOHN DOE",
  "account_type": "SAVINGS",
  "balance": 2500
}
```

Los documentos originales no se modifican.

## 6. Referencias a campos (Field Paths)

El símbolo `$` antes del nombre de un campo permite acceder a su valor dentro de una expresión.

| Expresión           | Descripción                    |
| ------------------- | ------------------------------ |
| `"account_holder"`  | Cadena de texto literal        |
| `"$account_holder"` | Valor del campo account_holder |
| `"$balance"`        | Valor del campo balance        |
| `"$address.city"`   | Valor de un campo anidado      |

**Ejemplo:**

```python
{"$toUpper": "$account_holder"}
```

MongoDB obtiene el valor del campo `account_holder` y lo convierte a mayúsculas.

## 7. Equivalencias entre mongosh y PyMongo

**mongosh:**

```javascript
db.accounts.aggregate([
  { $match: { balance: { $gt: 1000 } } },
  { $project: { _id: 0, balance: 1 } },
]);
```

**PyMongo:**

```python
collection.aggregate([
    {"$match": {"balance": {"$gt": 1000}}},
    {"$project": {"_id": 0, "balance": 1}}
])
```

La lógica es la misma; únicamente cambia la sintaxis del lenguaje.

## 8. Buenas prácticas

- Utilizar `find()` cuando no se requieran transformaciones o cálculos adicionales.
- Colocar `$match` al inicio del pipeline cuando sea posible.
- Utilizar índices para optimizar las consultas.
- Utilizar `$project` al final para definir los campos resultantes.
- Probar las etapas individualmente para facilitar la depuración.
- Realizar los cálculos directamente en MongoDB cuando resulte conveniente.
- Reutilizar la instancia de `MongoClient` en aplicaciones persistentes.

## 9. Resumen rápido

| Expresión                        | Función                          |
| -------------------------------- | -------------------------------- |
| `collection.aggregate(pipeline)` | Ejecutar una agregación          |
| `pipeline = [...]`               | Definir las etapas               |
| `{"$match": {...}}`              | Filtrar documentos               |
| `{"$project": {...}}`            | Seleccionar y transformar campos |
| `{"$gt": 1000}`                  | Comparar valores mayores a 1000  |
| `{"$toUpper": "$campo"}`         | Convertir un campo a mayúsculas  |
| `"_id": 0`                       | Excluir el identificador         |
| `for document in cursor`         | Recorrer los resultados          |

## Para recordar

- **Aggregation Framework:** permite realizar consultas avanzadas y procesar datos.
- **Pipeline:** lista de etapas consecutivas.
- **Stage:** diccionario que representa una operación.
- **Expression Operator:** operador que calcula o transforma valores.
- **Field Path:** referencia al valor de un campo mediante `$`.
- **aggregate():** método de PyMongo que ejecuta el pipeline y devuelve un cursor.
- **Persistencia:** las etapas utilizadas en este ejemplo no modifican los documentos originales.

**Concepto clave:** El Aggregation Framework permite delegar el procesamiento de datos a MongoDB, evitando tener que recuperar todos los documentos y realizar manualmente las transformaciones desde Python.

> Nota: La transcripción termina antes de mostrar el código de la demostración. Los ejemplos se han construido a partir de los objetivos descritos en el video.

![alt text](image.png)

![alt text](image-1.png)