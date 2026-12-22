# MongoDB: Consultar documentos en una colección

MongoDB utiliza el método `find()` para buscar y recuperar documentos de una colección.

## 1. Consultar documentos (find)

El método `find()` permite obtener todos los documentos de una colección o filtrarlos según determinadas condiciones.

**Sintaxis:**

```javascript
db.collection.find(filter)
```

**Consultar todos los documentos:**

```javascript
db.zips.find()
```

El método devuelve un **cursor**, que permite recorrer los documentos resultantes de la consulta.

Para visualizar más resultados dentro de `mongosh`, se utiliza:

```javascript
it
```

## 2. Operador de igualdad ($eq)

El operador `$eq` (*equal*) permite buscar documentos cuyo campo sea igual a un valor específico.

**Sintaxis explícita:**

```javascript
db.zips.find({ state: { $eq: "AZ" } })
```

**Sintaxis implícita:**

```javascript
db.zips.find({ state: "AZ" })
```

Ambas consultas devuelven los documentos cuyo estado es Arizona (`AZ`).

> **Importante:** No es necesario escribir `$eq` cuando se realiza una comparación directa de igualdad.

## 3. Operador de inclusión ($in)

El operador `$in` permite buscar documentos cuyo campo coincida con cualquiera de los valores especificados en un arreglo.

**Sintaxis:**

```javascript
db.collection.find({
  field: { $in: [value1, value2] }
})
```

**Ejemplo:**

```javascript
db.zips.find({
  city: { $in: ["PHOENIX", "CHICAGO"] }
})
```

Esta consulta devuelve todos los documentos cuya ciudad sea Phoenix o Chicago.

> **Importante:** `$in` requiere un arreglo de valores y basta con que coincida uno de ellos.

## 4. Resumen rápido

| Comando u operador | Función |
|---|---|
| `find()` | Consulta documentos |
| `$eq` | Compara un campo con un valor |
| `$in` | Compara un campo con varios valores posibles |
| `it` | Muestra más resultados del cursor |
| Cursor | Permite recorrer los resultados de una consulta |

## Para recordar  

- **Consultar todos:** `db.collection.find()`.
- **Buscar un valor:** `db.collection.find({ field: value })`.
- **Igualdad explícita:** `{ field: { $eq: value } }`.
- **Buscar varios valores posibles:** `{ field: { $in: [value1, value2] } }`.

**Concepto clave:** `$eq` busca coincidencias con un valor específico, mientras que `$in` busca coincidencias con cualquiera de los valores de un arreglo.