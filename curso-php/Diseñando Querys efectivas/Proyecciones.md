# MongoDB: Proyecciones (Projections)

Las proyecciones permiten seleccionar qué campos se devuelven como resultado de una consulta.

Por defecto, MongoDB devuelve todos los campos de los documentos que coinciden con el filtro.

Utilizar proyecciones reduce la cantidad de datos transferidos y puede mejorar el rendimiento de la aplicación.

## 1. Sintaxis básica

La proyección se especifica como segundo argumento del método `find()`.

```
db.collection.find(filter, projection)
```

**Valores de proyección:**

| Valor | Descripción      |
| ----- | ---------------- |
| `1`   | Incluir un campo |
| `0`   | Excluir un campo |

## 2. Incluir campos (Inclusion)

Para devolver únicamente determinados campos, se utiliza el valor `1`.

**Ejemplo:** consultar restaurantes del sector 818 y mostrar su nombre y resultado de inspección.

```
db.inspections.find(
  { sector: "Restaurant - 818" },
  { business_name: 1, result: 1 }
)
```

Esta consulta devuelve los campos:

- `_id`
- `business_name`
- `result`

> **Importante:** El campo `_id` se incluye por defecto.

## 3. Excluir el campo \_id

Para evitar que MongoDB devuelva el identificador del documento, se utiliza `_id: 0`.

```
db.inspections.find(
  { sector: "Restaurant - 818" },
  { business_name: 1, result: 1, _id: 0 }
)
```

Ahora únicamente se devuelven los campos `business_name` y `result`.

## 4. Excluir campos (Exclusion)

Para excluir determinados campos del resultado, se utiliza el valor `0`.

**Ejemplo:** consultar inspecciones aprobadas o con advertencias, excluyendo la fecha.

```
db.inspections.find(
  { result: { $in: ["Pass", "Warning"] } },
  { date: 0 }
)
```

MongoDB devuelve todos los campos excepto `date`.

## 5. Proyecciones en documentos anidados

Podemos utilizar la notación de punto (*Dot Notation*) para incluir o excluir campos de un subdocumento.

**Ejemplo:** excluir la fecha y el código postal de la dirección.

```
db.inspections.find(
  { result: { $in: ["Pass", "Warning"] } },
  { date: 0, "address.zip": 0 }
)
```

> **Importante:** Los campos que utilizan notación de punto deben escribirse entre comillas.

## 6. Reglas de las proyecciones

No se pueden combinar inclusiones (`1`) y exclusiones (`0`) en una misma proyección, excepto para el campo `_id`.

**Incorrecto:**

```
db.inspections.find(
  {},
  { business_name: 1, date: 0 }
)
```

**Correcto:**

```
db.inspections.find(
  {},
  { business_name: 1, _id: 0 }
)
```

## 7. Resumen rápido

| Proyección             | Función                   |
| ---------------------- | ------------------------- |
| `{ field: 1 }`         | Incluye un campo          |
| `{ field: 0 }`         | Excluye un campo          |
| `{ _id: 0 }`           | Excluye el identificador  |
| `{ "address.zip": 0 }` | Excluye un campo anidado  |
| `{}`                   | Devuelve todos los campos |

## Para recordar

- **Incluir campos:** utilizar `1`.
- **Excluir campos:** utilizar `0`.
- **Identificador:** `_id` se incluye por defecto.
- **Campos anidados:** utilizar Dot Notation.
- **Restricción:** no mezclar inclusión y exclusión, excepto con `_id`.
- **Buena práctica:** devolver únicamente los campos necesarios para la aplicación.

**Concepto clave:** El filtro determina qué documentos se devuelven, mientras que la proyección determina qué campos de esos documentos se muestran.

Corregir el ejemplo del sector 818Añadir consultas completas con resultados