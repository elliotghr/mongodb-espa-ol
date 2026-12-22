# MongoDB: Etapas de agregación $match y $group

Las etapas `$match` y `$group` son dos de las operaciones más utilizadas dentro del Aggregation Framework de MongoDB.

- **`$match`:** filtra documentos según determinadas condiciones.
- **`$group`:** agrupa documentos y permite calcular estadísticas sobre cada grupo.

## 1. Etapa $match

La etapa `$match` filtra los documentos que cumplen determinadas condiciones y los envía a la siguiente etapa del pipeline.

Utiliza la misma sintaxis de filtrado que `find()`.

**Sintaxis:**

```javascript
db.collection.aggregate([{ $match: { campo: valor } }]);
```

**Ejemplo:** obtener todos los códigos postales del estado de California.

```javascript
db.zips.aggregate([
  {
    $match: {
      state: "CA",
    },
  },
]);
```

Equivalente a:

```javascript
db.zips.find({ state: "CA" });
```

> **Buena práctica:** colocar `$match` lo antes posible en el pipeline para aprovechar los índices cuando sea posible y reducir la cantidad de documentos procesados.

## 2. Etapa $group

La etapa `$group` agrupa documentos según una clave de agrupación (_Group Key_).

Devuelve un documento por cada valor distinto de la clave de agrupación.

**Sintaxis:**

```javascript
{
    $group: {
        _id: "$campo",
        nuevo_campo: { acumulador: expresion }
    }
}
```

**Componentes:**

- `_id`: clave de agrupación obligatoria.
- `"$campo"`: referencia al valor del campo por el que se agrupará.
- `nuevo_campo`: nombre del campo calculado.
- `acumulador`: operación que procesa los valores de cada grupo.

**Ejemplo:** agrupar códigos postales por ciudad.

```javascript
db.zips.aggregate([
  {
    $group: {
      _id: "$city",
    },
  },
]);
```

En este caso, se obtiene un documento por cada ciudad distinta.

## 3. Acumuladores (Accumulators)

Los acumuladores permiten realizar cálculos sobre los documentos que pertenecen a un grupo.

| Acumulador  | Descripción                        |
| ----------- | ---------------------------------- |
| `$count`    | Cuenta los documentos              |
| `$sum`      | Suma valores                       |
| `$avg`      | Calcula el promedio                |
| `$min`      | Obtiene el valor mínimo            |
| `$max`      | Obtiene el valor máximo            |
| `$push`     | Agrega valores a un arreglo        |
| `$addToSet` | Agrega valores únicos a un arreglo |

**Ejemplo:** contar los códigos postales de cada ciudad.

```javascript
db.zips.aggregate([
  {
    $group: {
      _id: "$city",
      totalZips: { $count: {} },
    },
  },
]);
```

También podemos utilizar `$sum: 1` para obtener el mismo conteo.

```javascript
{
    $group: {
        _id: "$city",
        totalZips: { $sum: 1 }
    }
}
```

## 4. Combinar $match y $group

Podemos combinar ambas etapas para contar cuántos códigos postales existen en cada ciudad de California.

```javascript
db.zips.aggregate([
  {
    $match: {
      state: "CA",
    },
  },
  {
    $group: {
      _id: "$city",
      totalZips: { $count: {} },
    },
  },
]);
```

### Flujo de ejecución

```text
Colección zips
       │
       ▼
    $match
Filtrar state = "CA"
       │
       ▼
    $group
Agrupar por ciudad
       │
       ▼
    $count
Contar documentos de cada grupo
       │
       ▼
 Resultado final
```

En este ejemplo, `$count` es un acumulador dentro de `$group`, no una etapa independiente.

**Ejemplo de resultado (datos ilustrativos):**

```json
[
  { "_id": "LOS ANGELES", "totalZips": 95 },
  { "_id": "SAN FRANCISCO", "totalZips": 30 },
  { "_id": "SAN DIEGO", "totalZips": 40 }
]
```

## 5. Agrupar todos los documentos

Si queremos realizar cálculos sobre todos los documentos sin separarlos en grupos, podemos utilizar `_id: null`.

```javascript
db.zips.aggregate([
  {
    $match: {
      state: "CA",
    },
  },
  {
    $group: {
      _id: null,
      totalZips: { $count: {} },
    },
  },
]);
```

Esto devuelve el total de códigos postales de California en un único documento, siempre que existan coincidencias.

## 6. Aggregation con PyMongo

El mismo pipeline puede ejecutarse desde Python.

```python
pipeline = [
    {
        "$match": {
            "state": "CA"
        }
    },
    {
        "$group": {
            "_id": "$city",
            "totalZips": {"$count": {}}
        }
    }
]

cursor = db["zips"].aggregate(pipeline)

for document in cursor:
    print(document)
```

## 7. Diferencias entre $match y $group

| Característica                       | `$match` | `$group`   |
| ------------------------------------ | -------- | ---------- |
| Filtrar documentos                   | Sí       | No         |
| Agrupar documentos                   | No       | Sí         |
| Utilizar acumuladores                | No       | Sí         |
| Requiere `_id`                       | No       | Sí         |
| Modifica la estructura del resultado | No       | Sí         |
| Equivalencia aproximada en SQL       | `WHERE`  | `GROUP BY` |

## 8. Resumen rápido

| Expresión                 | Función                            |
| ------------------------- | ---------------------------------- |
| `$match: { state: "CA" }` | Filtra documentos                  |
| `_id: "$city"`            | Agrupa por ciudad                  |
| `_id: null`               | Agrupa todos los documentos        |
| `$count: {}`              | Cuenta documentos por grupo        |
| `$sum: 1`                 | Alternativa para contar documentos |
| `$sum: "$population"`     | Suma los valores de población      |
| `$avg: "$population"`     | Calcula el promedio de población   |

## Para recordar

- **$match:** filtra documentos utilizando la sintaxis de `find()`.
- **$group:** agrupa documentos según una clave.
- **\_id:** define la clave de agrupación.
- **Acumuladores:** permiten realizar cálculos por grupo.
- **Field Path:** utilizar `$` para referenciar el valor de un campo.
- **Rendimiento:** colocar `$match` antes de `$group` cuando sea posible.
- **Persistencia:** estas etapas no modifican los documentos originales.
- **Orden:** `$group` no garantiza el orden de los resultados; utilizar `$sort` si es necesario.

**Concepto clave:** `$match` determina qué documentos serán procesados, mientras que `$group` determina cómo serán agrupados y qué cálculos se realizarán sobre ellos.

![alt text](image-3.png)

![alt text](image-4.png)