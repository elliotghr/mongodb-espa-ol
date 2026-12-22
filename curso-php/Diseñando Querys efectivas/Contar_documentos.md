# MongoDB: Contar documentos (countDocuments)

El método `countDocuments()` permite contar la cantidad de documentos de una colección que coinciden con una consulta.

## 1. Sintaxis básica

```javascript
db.collection.countDocuments(filter, options);
```

**Parámetros:**

- **filter:** criterios para seleccionar los documentos que se desean contar.
- **options:** opciones adicionales que modifican el comportamiento del conteo (opcional).

El método devuelve un valor numérico con la cantidad de documentos encontrados.

## 2. Contar todos los documentos

Para contar todos los documentos de una colección, se utiliza un filtro vacío `{}`.

```javascript
db.trips.countDocuments({});
```

**Resultado:**

```javascript
10000;
```

## 3. Contar documentos con un filtro

Podemos utilizar operadores de comparación para contar únicamente los documentos que cumplan una condición.

**Ejemplo:** contar los viajes cuya duración sea mayor a 120.

```javascript
db.trips.countDocuments({
  tripduration: { $gt: 120 },
});
```

## 4. Contar documentos con múltiples condiciones

También podemos combinar condiciones mediante operadores lógicos.

**Ejemplo:** contar los viajes de suscriptores cuya duración sea mayor a 120.

```javascript
db.trips.countDocuments({
  tripduration: { $gt: 120 },
  usertype: "Subscriber",
});
```

Ambas condiciones deben cumplirse debido al operador `$and` implícito.

> **Nota:** La unidad de duración depende de cómo estén almacenados los datos en la colección.

## 5. Diferencia entre find() y countDocuments()

| Método             | Descripción                                       | Resultado        |
| ------------------ | ------------------------------------------------- | ---------------- |
| `find()`           | Consulta documentos                               | Cursor           |
| `findOne()`        | Consulta un único documento                       | Documento o null |
| `countDocuments()` | Cuenta los documentos que coinciden con el filtro | Número entero    |

## 6. Resumen rápido

| Comando                                              | Función                                         |
| ---------------------------------------------------- | ----------------------------------------------- |
| `countDocuments({})`                                 | Cuenta todos los documentos                     |
| `countDocuments({ field: value })`                   | Cuenta documentos con un valor específico       |
| `countDocuments({ field: { $gt: 120 } })`            | Cuenta documentos con valores mayores a 120     |
| `countDocuments({ field1: value1, field2: value2 })` | Cuenta documentos que cumplen ambas condiciones |

## Para recordar

- **Contar todos:** `countDocuments({})`.
- **Contar con condiciones:** `countDocuments(filter)`.
- **Operadores compatibles:** `$eq`, `$gt`, `$lt`, `$in`, `$and`, `$or`, entre otros.
- **Sin coincidencias:** devuelve `0`.
- **Resultado:** devuelve una cantidad, no los documentos.

**Concepto clave:** `countDocuments()` utiliza los mismos criterios de filtrado que `find()`, pero devuelve únicamente el número de documentos que coinciden con la consulta.
