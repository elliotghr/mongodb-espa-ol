# MongoDB: Operadores de comparación

Los operadores de comparación permiten consultar documentos comparando el valor de un campo con un valor específico.

## 1. Sintaxis básica

```javascript
db.collection.find({
  field: { $operator: value },
});
```

Todos los operadores comienzan con el símbolo `$` para distinguirlos de los campos de un documento.

## 2. Mayor que ($gt)

El operador `$gt` (_Greater Than_) devuelve documentos cuyo valor es mayor al especificado, sin incluirlo.

**Ejemplo:** buscar ventas con productos cuyo precio sea mayor a 50.

```javascript
db.sales.find({
  "items.price": { $gt: 50 },
});
```

## 3. Menor que ($lt)

El operador `$lt` (_Less Than_) devuelve documentos cuyo valor es menor al especificado, sin incluirlo.

**Ejemplo:** buscar ventas con productos cuyo precio sea menor a 50.

```javascript
db.sales.find({
  "items.price": { $lt: 50 },
});
```

## 4. Menor o igual que ($lte)

El operador `$lte` (_Less Than or Equal_) devuelve documentos cuyo valor es menor o igual al especificado.

**Ejemplo:** buscar clientes de 65 años o menos.

```javascript
db.sales.find({
  "customer.age": { $lte: 65 },
});
```

## 5. Mayor o igual que ($gte)

El operador `$gte` (_Greater Than or Equal_) devuelve documentos cuyo valor es mayor o igual al especificado.

**Ejemplo:** buscar clientes de 65 años o más.

```javascript
db.sales.find({
  "customer.age": { $gte: 65 },
});
```

## 6. Notación de punto (Dot Notation)

La notación de punto permite acceder a campos dentro de documentos anidados o arreglos de subdocumentos.

```javascript
"items.price";
"customer.age";
```

Cuando se consulta un arreglo de subdocumentos, basta con que al menos un elemento cumpla la condición para devolver el documento completo.

## 7. Combinar operadores de comparación

También podemos combinar operadores para establecer rangos de valores.

**Ejemplo:** buscar clientes entre 18 y 65 años, inclusive.

```javascript
db.sales.find({
  "customer.age": {
    $gte: 18,
    $lte: 65,
  },
});
```

## 8. Resumen rápido

| Operador | Significado       | Equivalencia |
| -------- | ----------------- | ------------ |
| `$gt`    | Mayor que         | `>`          |
| `$lt`    | Menor que         | `<`          |
| `$gte`   | Mayor o igual que | `>=`         |
| `$lte`   | Menor o igual que | `<=`         |

## Para recordar

- **GT:** Greater Than.
- **LT:** Less Than.
- **GTE:** Greater Than or Equal.
- **LTE:** Less Than or Equal.
- **Dot Notation:** permite acceder a campos anidados.

**Concepto clave:** Los operadores `$gt` y `$lt` excluyen el valor especificado, mientras que `$gte` y `$lte` lo incluyen.
