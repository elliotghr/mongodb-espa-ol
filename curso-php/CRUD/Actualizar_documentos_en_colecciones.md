# MongoDB: Actualizar documentos en una colección

MongoDB permite modificar documentos mediante el método `updateOne()` y operadores de actualización como `$set` y `$push`.

## 1. Actualizar un documento (updateOne)

El método `updateOne()` permite actualizar un único documento que coincida con un filtro.

**Sintaxis:**

```javascript
db.collection.updateOne(filter, update, options)
```

**Parámetros:**

- **filter:** criterios para seleccionar el documento.
- **update:** operaciones de actualización que se aplicarán.
- **options:** opciones adicionales (opcional).

Si ningún documento coincide con el filtro, no se realiza ninguna actualización por defecto.

## 2. Operador $set

El operador `$set` permite agregar un nuevo campo o reemplazar el valor de un campo existente.

**Ejemplo:**

```javascript
db.podcasts.updateOne(
  { title: "MongoDB Podcast" },
  { $set: { subscribers: 98562 } }
)
```

- Si `subscribers` no existe, se crea.
- Si `subscribers` existe, se reemplaza su valor.

**Respuesta:**

```javascript
{
  acknowledged: true,
  matchedCount: 1,
  modifiedCount: 1,
  upsertedCount: 0
}
```

## 3. Opción upsert

La opción `upsert` (*update or insert*) permite actualizar un documento existente o insertar uno nuevo si no existe.

**Ejemplo:**

```javascript
db.podcasts.updateOne(
  { title: "MongoDB Podcast" },
  { $set: { subscribers: 98562 } },
  { upsert: true }
)
```

**Comportamiento:**

- Si el documento existe, se actualiza.
- Si el documento no existe, se inserta.
- Por defecto, `upsert` es `false`.

> **Importante:** `upsert` es una opción de actualización, no un operador.

## 4. Operador $push

El operador `$push` permite agregar un elemento al final de un arreglo.

**Ejemplo:**

```javascript
db.podcasts.updateOne(
  { title: "MongoDB Podcast" },
  { $push: { hosts: "Nic Raboy" } }
)
```

**Resultado:**

```javascript
{
  title: "MongoDB Podcast",
  subscribers: 98562,
  hosts: ["Nic Raboy"]
}
```

- Si el arreglo existe, agrega el elemento.
- Si el campo no existe, crea el arreglo con el elemento.
- Si el campo existe y no es un arreglo, genera un error.
- Permite agregar valores duplicados.

## 5. Verificar una actualización

Podemos utilizar `findOne()` para comprobar que los cambios se aplicaron correctamente.

```javascript
db.podcasts.findOne({
  title: "MongoDB Podcast"
})
```

**Campos de respuesta de updateOne():**

| Campo | Descripción |
|---|---|
| `acknowledged` | Indica si la escritura fue reconocida |
| `matchedCount` | Número de documentos encontrados |
| `modifiedCount` | Número de documentos modificados |
| `upsertedCount` | Número de documentos insertados mediante upsert |
| `upsertedId` | Identificador del documento insertado mediante upsert |

## 6. Resumen rápido

| Método, operador u opción | Función |
|---|---|
| `updateOne()` | Actualiza un único documento |
| `$set` | Agrega campos o reemplaza valores |
| `$push` | Agrega elementos a un arreglo |
| `upsert: true` | Inserta un documento si no existe |
| `findOne()` | Consulta un único documento |

## Para recordar

- **Actualizar un campo:** `$set: { field: value }`.
- **Agregar un elemento a un arreglo:** `$push: { field: value }`.
- **Actualizar o insertar:** `{ upsert: true }`.
- **Verificar cambios:** `findOne()`.

**Concepto clave:** `$set` modifica valores de campos, `$push` agrega elementos a arreglos y `upsert` permite insertar documentos cuando no existe una coincidencia con el filtro.