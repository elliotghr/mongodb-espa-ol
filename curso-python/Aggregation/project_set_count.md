# MongoDB: Etapas de agregación $project, $set y $count

Estas tres etapas del Aggregation Framework permiten controlar la estructura de los documentos, agregar o modificar campos y contar los resultados de un pipeline.

## 1. Etapa $project

La etapa `$project` determina la estructura de los documentos resultantes.

Permite:

- Incluir campos existentes.
- Excluir campos.
- Crear nuevos campos.
- Renombrar campos en el resultado.
- Calcular nuevos valores.

**Sintaxis:**

```javascript
{
    $project: {
        campo1: 1,
        campo2: 1,
        _id: 0
    }
}
```

| Valor      | Descripción                        |
| ---------- | ---------------------------------- |
| `1`        | Incluir campo                      |
| `0`        | Excluir campo                      |
| `"$campo"` | Referenciar el valor de otro campo |
| Expresión  | Calcular un nuevo valor            |

### Incluir campos

```javascript
db.zips.aggregate([
  {
    $project: {
      state: 1,
      zip: 1,
      _id: 0,
    },
  },
]);
```

### Excluir campos

```javascript
db.zips.aggregate([
  {
    $project: {
      loc: 0,
      pop: 0,
    },
  },
]);
```

### Crear o renombrar campos

```javascript
db.zips.aggregate([
  {
    $project: {
      _id: 0,
      state: 1,
      zip: 1,
      population: "$pop",
    },
  },
]);
```

**Documento original:**

```json
{
  "_id": "11226",
  "city": "BROOKLYN",
  "state": "NY",
  "zip": "11226",
  "pop": 111396
}
```

**Resultado:**

```json
{
  "state": "NY",
  "zip": "11226",
  "population": 111396
}
```

**Consideraciones:**

- `_id` se incluye por defecto.
- No se puede combinar inclusión y exclusión de campos, excepto para excluir `_id`.
- Generalmente se recomienda utilizar `$project` al final del pipeline para definir la estructura del resultado.

## 2. Etapa $set

La etapa `$set` permite agregar nuevos campos o modificar campos existentes dentro del pipeline, conservando los demás campos del documento.

**Sintaxis:**

```javascript
{
  $set: {
    campo: valor;
  }
}
```

### Agregar un campo

```javascript
db.zips.aggregate([
  {
    $set: {
      country: "USA",
    },
  },
]);
```

### Modificar un campo existente

```javascript
db.zips.aggregate([
  {
    $set: {
      pop: { $multiply: ["$pop", 2] },
    },
  },
]);
```

### Crear un campo calculado

Calcular la población estimada para 2022, considerando un crecimiento del 0.31%.

```javascript
db.zips.aggregate([
  {
    $set: {
      pop_2022: {
        $round: [{ $multiply: ["$pop", 1.0031] }, 0],
      },
    },
  },
]);
```

**Operadores utilizados:**

| Operador    | Descripción                       |
| ----------- | --------------------------------- |
| `$multiply` | Multiplica valores                |
| `$round`    | Redondea un valor numérico        |
| `"$pop"`    | Referencia al valor del campo pop |
| `1.0031`    | Factor de crecimiento del 0.31%   |
| `0`         | Redondear a cero decimales        |

**Resultado ilustrativo:**

```json
{
  "_id": "11226",
  "city": "BROOKLYN",
  "state": "NY",
  "zip": "11226",
  "pop": 111396,
  "pop_2022": 111741
}
```

El nuevo campo estará disponible para las siguientes etapas del pipeline.

> **Importante:** `$set` como etapa de agregación no modifica permanentemente los documentos originales, a diferencia del operador `$set` utilizado en `updateOne()` o `updateMany()`.

## 3. Etapa $count

La etapa `$count` cuenta la cantidad de documentos que recibe y devuelve un único documento con el total.

Recibe una cadena de texto que representa el nombre del campo resultante.

**Sintaxis:**

```javascript
{
  $count: "nombre_campo";
}
```

**Ejemplo:** contar todos los códigos postales.

```javascript
db.zips.aggregate([{ $count: "total_zips" }]);
```

**Resultado del curso:**

```json
{
  "total_zips": 29470
}
```

### Combinar $match y $count

Contar únicamente los códigos postales de California.

```javascript
db.zips.aggregate([{ $match: { state: "CA" } }, { $count: "total_zips" }]);
```

Equivalente a:

```javascript
db.zips.countDocuments({ state: "CA" });
```

La diferencia es que `$count` devuelve un documento, mientras que `countDocuments()` devuelve un número.

> Si ningún documento llega a la etapa `$count`, el pipeline devuelve un resultado vacío, no un documento con valor 0.

## 4. Diferencias entre $project y $set

| Característica                             | `$project` | `$set` |
| ------------------------------------------ | ---------- | ------ |
| Incluir campos específicos                 | Sí         | No     |
| Excluir campos                             | Sí         | No     |
| Crear campos                               | Sí         | Sí     |
| Modificar campos                           | Sí         | Sí     |
| Calcular valores                           | Sí         | Sí     |
| Conservar automáticamente los demás campos | No siempre | Sí     |
| Modificar documentos originales            | No         | No     |

`$set` es un alias de la etapa `$addFields`.

## 5. Diferencias entre $count como etapa y acumulador

### Como etapa
