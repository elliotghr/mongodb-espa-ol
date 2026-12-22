# MongoDB: Eliminar documentos de una colección

MongoDB proporciona dos métodos para eliminar documentos de una colección: `deleteOne()` y `deleteMany()`.

## 1. Eliminar un documento (deleteOne)

El método `deleteOne()` permite eliminar un único documento que coincida con un filtro.

**Sintaxis:**

```javascript
db.collection.deleteOne(filter, options);
```

**Parámetros:**

- **filter:** criterios para seleccionar el documento.
- **options:** opciones adicionales (opcional).

**Ejemplo:**

```javascript
db.podcasts.deleteOne({
  _id: ObjectId("507f1f77bcf86cd799439011"),
});
```

**Respuesta:**

```javascript
{
  acknowledged: true,
  deletedCount: 1
}
```

> **Importante:** Si varios documentos coinciden con el filtro, `deleteOne()` solamente elimina uno. Se recomienda utilizar el campo `_id` para identificar un documento específico.

## 2. Eliminar múltiples documentos (deleteMany)

El método `deleteMany()` permite eliminar todos los documentos que coincidan con un filtro.

**Sintaxis:**

```javascript
db.collection.deleteMany(filter, options);
```

**Ejemplo:**

Eliminar todos los podcasts de la categoría `crime`.

```javascript
db.podcasts.deleteMany({
  category: "crime",
});
```

**Respuesta:**

```javascript
{
  acknowledged: true,
  deletedCount: 3
}
```

> **Importante:** Ejecutar `deleteMany({})` elimina todos los documentos de la colección, pero conserva la colección y sus índices.

## 3. Verificar documentos antes de eliminarlos

Es recomendable utilizar `find()` con el mismo filtro antes de ejecutar una eliminación.

**Buscar por categoría:**

```javascript
db.podcasts.find({ category: "crime" });
```

**Buscar por fecha:**

```javascript
db.podcasts.find({
  uploaded: ISODate("2020-04-28"),
});
```

`ISODate()` permite representar fechas en MongoDB Shell. En este ejemplo, se busca una coincidencia exacta con la medianoche UTC de la fecha indicada.

## 4. Campos de respuesta

| Campo          | Descripción                           |
| -------------- | ------------------------------------- |
| `acknowledged` | Indica si la operación fue reconocida |
| `deletedCount` | Número de documentos eliminados       |

Si ningún documento coincide con el filtro, `deletedCount` será `0`.

## 5. Resumen rápido

| Método           | Función                                                  |
| ---------------- | -------------------------------------------------------- |
| `deleteOne()`    | Elimina un único documento                               |
| `deleteMany()`   | Elimina todos los documentos que coincidan con el filtro |
| `deleteMany({})` | Elimina todos los documentos de la colección             |
| `find()`         | Verifica los documentos antes de eliminarlos             |
| `ISODate()`      | Representa valores de fecha                              |

## Para recordar

- **Eliminar un documento:** `deleteOne({ field: value })`.
- **Eliminar varios documentos:** `deleteMany({ field: value })`.
- **Eliminar todos los documentos:** `deleteMany({})`.
- **Verificar documentos eliminados:** `deletedCount`.
- **Buena práctica:** ejecutar `find()` con el mismo filtro antes de eliminar documentos.

**Concepto clave:** `deleteOne()` elimina únicamente un documento, mientras que `deleteMany()` elimina todos los documentos que coincidan con el filtro especificado.
