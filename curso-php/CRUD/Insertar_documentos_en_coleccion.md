# MongoDB: Insertar documentos en una colección

MongoDB proporciona dos métodos para insertar documentos en una colección: `insertOne()` e `insertMany()`.

## 1. Insertar un documento (insertOne)

El método `insertOne()` permite insertar un único documento en una colección.

**Sintaxis:**

```javascript
db.collection.insertOne(document);
```

**Ejemplo:**

```javascript
db.grades.insertOne({
  student_id: 1,
  score: 95,
});
```

**Respuesta:**

```javascript
{
  acknowledged: true,
  insertedId: ObjectId("...")
}
```

- **acknowledged:** confirma que la operación fue reconocida.
- **insertedId:** identificador del documento insertado.

> **Importante:** Si la colección no existe, MongoDB la crea automáticamente. Verificar el nombre de la colección para evitar crear colecciones innecesarias.

## 2. Insertar múltiples documentos (insertMany)

El método `insertMany()` permite insertar varios documentos en una sola operación.

**Sintaxis:**

```javascript
db.collection.insertMany([document1, document2]);
```

**Ejemplo:**

```javascript
db.grades.insertMany([
  { student_id: 2, score: 85 },
  { student_id: 3, score: 90 },
  { student_id: 4, score: 100 },
]);
```

**Respuesta:**

```javascript
{
  acknowledged: true,
  insertedIds: {
    '0': ObjectId("..."),
    '1': ObjectId("..."),
    '2': ObjectId("...")
  }
}
```

> **Importante:** `insertMany()` recibe un arreglo de documentos separados por comas.

## 3. Identificador único (\_id)

Cada documento en MongoDB debe tener un campo `_id`.

Características:

- Es obligatorio.
- Debe ser único dentro de la colección.
- MongoDB genera automáticamente un `ObjectId` si no se proporciona.
- También puede definirse manualmente.

**Ejemplo:**

```javascript
db.grades.insertOne({
  _id: 100,
  student_id: 5,
  score: 98,
});
```

## 4. Resumen rápido

| Concepto       | Descripción                            |
| -------------- | -------------------------------------- |
| `insertOne()`  | Inserta un único documento             |
| `insertMany()` | Inserta múltiples documentos           |
| `_id`          | Identificador único del documento      |
| `ObjectId`     | Identificador generado automáticamente |
| `acknowledged` | Indica si la escritura fue reconocida  |
| `insertedId`   | ID del documento insertado             |
| `insertedIds`  | IDs de los documentos insertados       |

## Para recordar

- **Un documento:** `insertOne({ ... })`.
- **Varios documentos:** `insertMany([{ ... }, { ... }])`.
- **Colección inexistente:** MongoDB la crea automáticamente.
- **Sin campo `_id`:** MongoDB genera un identificador automáticamente.

**Concepto clave:** `insertOne()` recibe un documento, mientras que `insertMany()` recibe un arreglo de documentos.
