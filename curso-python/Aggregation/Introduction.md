# MongoDB: Introducción al Aggregation Framework

El **Aggregation Framework** es una herramienta de MongoDB que permite analizar, filtrar, agrupar, ordenar y transformar documentos mediante una secuencia de operaciones.

Se utiliza principalmente para generar estadísticas, reportes y resúmenes de datos.

## 1. ¿Qué es un Aggregation Pipeline?

Un **Aggregation Pipeline** (tubería de agregación) es una secuencia de etapas (_stages_) que procesan documentos.

La salida de cada etapa se convierte en la entrada de la siguiente.

```text
Colección MongoDB
        │
        ▼
     $match
  Filtrar documentos
        │
        ▼
     $group
  Agrupar documentos
        │
        ▼
     $sort
  Ordenar resultados
        │
        ▼
   Resultado final
```

El orden de las etapas es importante, ya que determina cómo se procesan los datos.

## 2. Sintaxis básica

Para ejecutar un pipeline se utiliza el método `aggregate()`.

```javascript
db.collection.aggregate([
    { $stage1: { ... } },
    { $stage2: { ... } },
    { $stage3: { ... } }
])
```

**Componentes:**

- `collection`: colección que se desea consultar.
- `aggregate()`: método que ejecuta la agregación.
- `[]`: arreglo que contiene las etapas del pipeline.
- `stage`: operación individual de agregación.

## 3. Principales etapas (Stages)

| Etapa      | Descripción                                    |
| ---------- | ---------------------------------------------- |
| `$match`   | Filtra documentos según condiciones            |
| `$group`   | Agrupa documentos según determinados criterios |
| `$sort`    | Ordena los resultados                          |
| `$project` | Selecciona, modifica o calcula campos          |
| `$limit`   | Limita la cantidad de documentos               |
| `$skip`    | Omite una cantidad de documentos               |
| `$count`   | Cuenta los documentos                          |
| `$unwind`  | Descompone un arreglo en múltiples documentos  |
| `$lookup`  | Combina documentos de diferentes colecciones   |
| `$set`     | Agrega o modifica campos                       |

## 4. Etapa $match

Permite filtrar documentos utilizando la misma sintaxis de consulta que `find()`.

**Ejemplo:** obtener cuentas con un saldo mayor a 4700.

```javascript
db.accounts.aggregate([
  {
    $match: {
      balance: { $gt: 4700 },
    },
  },
]);
```

Equivalente a:

```javascript
db.accounts.find({
  balance: { $gt: 4700 },
});
```

## 5. Etapa $group

Permite agrupar documentos y realizar operaciones como sumas, promedios y conteos.

**Ejemplo:** agrupar cuentas bancarias por tipo de cuenta.

```javascript
db.accounts.aggregate([
  {
    $group: {
      _id: "$account_type",
      total: { $sum: 1 },
      average_balance: { $avg: "$balance" },
    },
  },
]);
```

En este ejemplo:

- `_id`: criterio de agrupación.
- `$sum`: cuenta los documentos de cada grupo al sumar `1` por documento.
- `$avg`: calcula el saldo promedio.

## 6. Etapa $sort

Permite ordenar los documentos.

```javascript
db.accounts.aggregate([
  {
    $sort: {
      balance: -1,
    },
  },
]);
```

| Valor | Orden       |
| ----- | ----------- |
| `1`   | Ascendente  |
| `-1`  | Descendente |

## 7. Referencias a campos (Field Paths)

Dentro de las expresiones de agregación, el símbolo `$` antes del nombre de un campo permite acceder a su valor.

| Expresión         | Significado                |
| ----------------- | -------------------------- |
| `"balance"`       | Cadena de texto literal    |
| `"$balance"`      | Valor del campo balance    |
| `"$first_name"`   | Valor del campo first_name |
| `"$address.city"` | Valor de un campo anidado  |

**Ejemplo:** generar un nombre de usuario concatenando dos campos mediante `$concat`.

```javascript
db.users.aggregate([
  {
    $project: {
      _id: 0,
      default_username: {
        $concat: ["$first_name", ".", "$last_name"],
      },
    },
  },
]);
```

**Documento original:**

```json
{
  "first_name": "John",
  "last_name": "Doe"
}
```

**Resultado:**

```json
{
  "default_username": "John.Doe"
}
```

## 8. Ejemplo de un pipeline completo

Obtener las cuentas con un saldo mayor a 2000, agruparlas por tipo de cuenta y ordenar los grupos por saldo total.

```javascript
db.accounts.aggregate([
  {
    $match: {
      balance: { $gt: 2000 },
    },
  },
  {
    $group: {
      _id: "$account_type",
      total_accounts: { $sum: 1 },
      total_balance: { $sum: "$balance" },
    },
  },
  {
    $sort: {
      total_balance: -1,
    },
  },
]);
```

**Flujo de ejecución:**

1. `$match`: filtra las cuentas con saldo mayor a 2000.
2. `$group`: agrupa las cuentas y calcula sus totales.
3. `$sort`: ordena los grupos de mayor a menor saldo total.

## 9. Aggregation Framework con PyMongo

También podemos ejecutar pipelines desde Python.

```python
pipeline = [
    {
        "$match": {
            "balance": {"$gt": 2000}
        }
    },
    {
        "$group": {
            "_id": "$account_type",
            "total_accounts": {"$sum": 1},
            "total_balance": {"$sum": "$balance"}
        }
    },
    {
        "$sort": {
            "total_balance": -1
        }
    }
]

cursor = accounts_collection.aggregate(pipeline)

for document in cursor:
    print(document)
```

PyMongo devuelve un cursor que permite recorrer los resultados de la agregación.

## 10. Diferencias entre find() y aggregate()

| Característica            | `find()`        | `aggregate()` |
| ------------------------- | --------------- | ------------- |
| Filtrar documentos        | Sí              | Sí            |
| Ordenar documentos        | Sí              | Sí            |
| Seleccionar campos        | Sí              | Sí            |
| Agrupar documentos        | No              | Sí            |
| Calcular estadísticas     | No directamente | Sí            |
| Transformar documentos    | Limitado        | Sí            |
| Combinar múltiples etapas | No              | Sí            |

## 11. Consideraciones importantes

- Las etapas se ejecutan siguiendo el orden del pipeline.
- Cada etapa recibe los resultados de la etapa anterior.
- Las agregaciones normalmente no modifican los documentos originales.
- `$out` y `$merge` son excepciones que permiten escribir resultados en una colección.
- Se recomienda utilizar `$match` al inicio del pipeline cuando sea posible para reducir la cantidad de documentos procesados.
- MongoDB Atlas cuenta con un editor visual para construir y probar pipelines etapa por etapa.

## Para recordar

- **Aggregation:** análisis, procesamiento y resumen de datos.
- **Pipeline:** secuencia de etapas de procesamiento.
- **Stage:** operación individual dentro del pipeline.
- **Método:** `aggregate([])`.
- **Filtrar:** `$match`.
- **Agrupar:** `$group`.
- **Ordenar:** `$sort`.
- **Transformar campos:** `$project`.
- **Referenciar valores:** `"$nombre_campo"`.
- **Buena práctica:** filtrar los documentos lo antes posible.

**Concepto clave:** El Aggregation Framework permite construir consultas avanzadas mediante etapas consecutivas, donde la salida de cada etapa se convierte en la entrada de la siguiente, facilitando el análisis y la transformación de datos directamente en MongoDB.

![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)