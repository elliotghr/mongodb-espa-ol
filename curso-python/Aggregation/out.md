# MongoDB: Etapa de agregación $out

La etapa `$out` permite almacenar los documentos resultantes de un Aggregation Pipeline en una colección de MongoDB.

A diferencia de otras etapas de agregación, `$out` permite persistir los resultados en la base de datos.

## 1. Etapa $out

La etapa `$out` escribe los resultados de un pipeline en una colección.

**Características:**

- Debe ser la última etapa del pipeline.
- Crea la colección si no existe.
- Reemplaza completamente la colección si ya existe.
- Permite almacenar resultados en la misma base de datos o en otra.
- No devuelve los documentos resultantes al ejecutar la agregación.

## 2. Sintaxis

### Guardar en la misma base de datos

```javascript
{
  $out: "nombre_coleccion";
}
```

### Guardar en otra base de datos

```javascript
{
    $out: {
        db: "nombre_base_datos",
        coll: "nombre_coleccion"
    }
}
```

| Parámetro | Descripción              |
| --------- | ------------------------ |
| `db`      | Base de datos de destino |
| `coll`    | Colección de destino     |

Si la base de datos o la colección no existen, MongoDB las crea, siempre que el usuario tenga los permisos necesarios.

## 3. Ejemplo de agregación

Obtener los estados de Estados Unidos cuya población total sea menor a un millón de habitantes.

Utilizaremos la colección `zips` de la base de datos `sample_training`.

```javascript
db.zips.aggregate([
  {
    $group: {
      _id: "$state",
      total_population: { $sum: "$pop" },
    },
  },
  {
    $match: {
      total_population: { $lt: 1000000 },
    },
  },
]);
```

**Etapas:**

1. `$group`: agrupa los códigos postales por estado y suma su población.
2. `$match`: filtra los estados con menos de un millón de habitantes.

En el ejemplo del curso, el pipeline devuelve ocho documentos.

## 4. Almacenar los resultados con $out

Agregamos `$out` al final del pipeline para almacenar los resultados en una colección llamada `small_states`.

```javascript
db.zips.aggregate([
  {
    $group: {
      _id: "$state",
      total_population: { $sum: "$pop" },
    },
  },
  {
    $match: {
      total_population: { $lt: 1000000 },
    },
  },
  {
    $out: "small_states",
  },
]);
```

### Flujo de ejecución

```text
Colección zips
       │
       ▼
     $group
Agrupar por estado
 y sumar población
       │
       ▼
     $match
Población < 1,000,000
       │
       ▼
      $out
Guardar resultados
       │
       ▼
Colección small_states
```

Los documentos resultantes quedan almacenados permanentemente en la colección `small_states`.

## 5. Verificar los resultados

Listar las colecciones disponibles:

```javascript
show collections
```

Consultar la nueva colección:

```javascript
db.small_states.find();
```

Contar los documentos almacenados:

```javascript
db.small_states.countDocuments({});
```

**Resultado del curso:**

```text
8
```

## 6. Guardar resultados en otra base de datos

También podemos almacenar los resultados en una base de datos diferente.

```javascript
db.zips.aggregate([
  {
    $group: {
      _id: "$state",
      total_population: { $sum: "$pop" },
    },
  },
  {
    $match: {
      total_population: { $lt: 1000000 },
    },
  },
  {
    $out: {
      db: "reports",
      coll: "small_states",
    },
  },
]);
```

Los resultados se almacenarán en:

```text
reports.small_states
```

## 7. Aggregation con PyMongo

```python
pipeline = [
    {
        "$group": {
            "_id": "$state",
            "total_population": {"$sum": "$pop"}
        }
    },
    {
        "$match": {
            "total_population": {"$lt": 1000000}
        }
    },
    {
        "$out": "small_states"
    }
]

db["zips"].aggregate(pipeline)

for document in db["small_states"].find():
    print(document)
```

## 8. Diferencias entre $out y $merge

MongoDB cuenta con dos etapas que permiten almacenar los resultados de una agregación.

| Característica                                       | `$out` | `$merge` |
| ---------------------------------------------------- | ------ | -------- |
| Almacenar resultados                                 | Sí     | Sí       |
| Crear colección si no existe                         | Sí     | Sí       |
| Reemplazar toda la colección                         | Sí     | No       |
| Actualizar documentos individuales                   | No     | Sí       |
| Insertar documentos sin eliminar los existentes      | No     | Sí       |
| Debe ser la última etapa                             | Sí     | Sí       |
| Admite colecciones de destino fragmentadas (sharded) | No     | Sí       |

## 9. Consideraciones importantes

- `$out` reemplaza completamente los datos de la colección de destino si la operación finaliza correctamente.
- No agrega los resultados a los documentos existentes.
- Requiere permisos de escritura en la colección de destino.
- No se puede utilizar dentro de una transacción.
- Los resultados almacenados no se actualizan automáticamente cuando cambia la colección de origen.
- Es necesario ejecutar nuevamente el pipeline para actualizar los resultados.

> **Advertencia:** verificar siempre el nombre de la colección de destino antes de ejecutar `$out` para evitar sobrescribir información importante.

## 10. Casos de uso

- Generar reportes.
- Almacenar estadísticas.
- Precalcular resultados de consultas complejas.
- Crear colecciones con información procesada.
- Generar resúmenes diarios o mensuales.
- Reducir el procesamiento de consultas repetitivas.
- Implementar vistas materializadas bajo demanda.

## 11. Resumen rápido

| Expresión                                       | Función                                           |
| ----------------------------------------------- | ------------------------------------------------- |
| `$out: "small_states"`                          | Guardar resultados en la misma base de datos      |
| `$out: { db: "reports", coll: "small_states" }` | Guardar resultados en otra base de datos          |
| `$group` → `$out`                               | Almacenar datos agrupados                         |
| `$match` → `$out`                               | Almacenar documentos filtrados                    |
| `$project` → `$out`                             | Almacenar documentos transformados                |
| `$merge`                                        | Alternativa para insertar o actualizar resultados |

## Para recordar

- **$out:** almacena los resultados de un pipeline en una colección.
- **Posición:** siempre debe ser la última etapa.
- **Creación:** crea la colección si no existe.
- **Reemplazo:** sobrescribe la colección si ya existe.
- **Persistencia:** los resultados se guardan en la base de datos.
- **Actualización:** requiere ejecutar nuevamente el pipeline.
- **Alternativa:** utilizar `$merge` cuando se necesite conservar o actualizar documentos existentes.

**Concepto clave:** `$out` permite convertir los resultados de una agregación en una colección persistente, facilitando la reutilización de información procesada sin necesidad de ejecutar constantemente el mismo pipeline.
