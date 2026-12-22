# MongoDB: Consultar arreglos (Arrays)

MongoDB permite buscar valores dentro de arreglos y utilizar el operador `$elemMatch` para aplicar múltiples condiciones sobre un mismo elemento.

## 1. Consultar valores dentro de un arreglo

Podemos utilizar una comparación de igualdad para buscar documentos que contengan un valor específico dentro de un arreglo.

**Ejemplo:** buscar cuentas que tengan el producto `InvestmentStock`.

```javascript
db.accounts.find({
  products: "InvestmentStock",
});
```

Esta consulta devuelve documentos donde:

- El campo `products` contiene un arreglo con el valor `InvestmentStock`.
- El campo `products` tiene directamente el valor `InvestmentStock`.

> **Importante:** Esta consulta no garantiza que el campo sea un arreglo.

## 2. Operador $elemMatch

El operador `$elemMatch` (_Element Match_) permite buscar documentos que contienen al menos un elemento de un arreglo que cumple las condiciones especificadas.

**Sintaxis:**

```javascript
db.collection.find({
  field: { $elemMatch: { condition } },
});
```

**Ejemplo:** buscar `InvestmentStock` únicamente dentro de arreglos.

```javascript
db.accounts.find({
  products: {
    $elemMatch: { $eq: "InvestmentStock" },
  },
});
```

A diferencia de una comparación directa, esta consulta únicamente devuelve documentos donde `products` es un arreglo que contiene dicho valor.

## 3. Utilizar $elemMatch con múltiples condiciones

El operador `$elemMatch` permite comprobar que un mismo elemento del arreglo cumpla varias condiciones simultáneamente.

**Ejemplo:** buscar ventas que contengan al menos una laptop con un precio mayor a 800 y una cantidad mayor o igual a 1.

```javascript
db.sales.find({
  items: {
    $elemMatch: {
      name: "laptop",
      price: { $gt: 800 },
      quantity: { $gte: 1 },
    },
  },
});
```

El mismo elemento del arreglo debe cumplir las tres condiciones:

- `name` debe ser igual a `laptop`.
- `price` debe ser mayor a 800.
- `quantity` debe ser mayor o igual a 1.

> **Importante:** `$elemMatch` garantiza que todas las condiciones se cumplan en un mismo elemento del arreglo, no en elementos diferentes.

## 4. Diferencia entre Dot Notation y $elemMatch

**Sin $elemMatch:**

```javascript
db.sales.find({
  "items.name": "laptop",
  "items.price": { $gt: 800 },
});
```

Las condiciones pueden cumplirse en diferentes elementos del arreglo.

**Con $elemMatch:**

```javascript
db.sales.find({
  items: {
    $elemMatch: {
      name: "laptop",
      price: { $gt: 800 },
    },
  },
});
```

Todas las condiciones deben cumplirse en el mismo elemento del arreglo.

## 5. Resumen rápido

| Operador o concepto | Función                                            |
| ------------------- | -------------------------------------------------- |
| `find()`            | Consulta documentos                                |
| `$eq`               | Busca coincidencias de igualdad                    |
| `$elemMatch`        | Busca un elemento que cumpla todas las condiciones |
| Dot Notation        | Permite acceder a campos anidados                  |
| Array               | Arreglo que contiene múltiples elementos           |

## Para recordar

- **Buscar un valor:** `{ field: value }`.
- **Buscar exclusivamente dentro de un arreglo:** `{ field: { $elemMatch: { $eq: value } } }`.
- **Múltiples condiciones:** utilizar `$elemMatch` para evaluar un mismo elemento.
- **Resultado:** la consulta devuelve el documento completo, no únicamente el elemento que coincide.

**Concepto clave:** `$elemMatch` garantiza que al menos un elemento del arreglo cumpla todas las condiciones especificadas simultáneamente.
