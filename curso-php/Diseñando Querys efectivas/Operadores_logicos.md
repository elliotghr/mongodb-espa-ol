# MongoDB: Operadores lógicos

Los operadores lógicos permiten combinar múltiples condiciones dentro de una consulta. Los principales operadores son `$and` y `$or`.

## 1. Operador $and

El operador `$and` devuelve los documentos que cumplen **todas las condiciones** especificadas.

**Sintaxis:**

```javascript
db.collection.find({
  $and: [{ condition1 }, { condition2 }],
});
```

**Ejemplo:** buscar vuelos de Southwest Airlines con una o más escalas.

```javascript
db.routes.find({
  $and: [{ "airline.name": "Southwest Airlines" }, { stops: { $gte: 1 } }],
});
```

Si alguna de las condiciones no se cumple, el documento no se incluye en los resultados.

## 2. Operador $and implícito

MongoDB permite simplificar las consultas con `$and` separando las condiciones mediante comas.

**Ejemplo:**

```javascript
db.routes.find({
  "airline.name": "Southwest Airlines",
  stops: { $gte: 1 },
});
```

Esta consulta devuelve los mismos resultados que el ejemplo anterior.

> **Importante:** No siempre es necesario escribir `$and` explícitamente.

## 3. Operador $or

El operador `$or` devuelve los documentos que cumplen **al menos una de las condiciones** especificadas.

**Sintaxis:**

```javascript
db.collection.find({
  $or: [{ condition1 }, { condition2 }],
});
```

**Ejemplo:** buscar vuelos cuyo aeropuerto de origen o destino sea Seattle (SEA).

```javascript
db.routes.find({
  $or: [{ src_airport: "SEA" }, { dst_airport: "SEA" }],
});
```

Basta con que una de las condiciones se cumpla para incluir el documento en los resultados.

## 4. Combinar operadores $and y $or

Los operadores lógicos pueden combinarse para realizar consultas más complejas.

**Ejemplo:** buscar vuelos con origen o destino en Seattle que sean operados por American Airlines o utilicen un Airbus 320 (código `320`).

```javascript
db.routes.find({
  $and: [
    {
      $or: [{ src_airport: "SEA" }, { dst_airport: "SEA" }],
    },
    {
      $or: [{ "airline.name": "American Airlines" }, { airplane: "320" }],
    },
  ],
});
```

## 5. Evitar operadores duplicados

**Incorrecto:**

```javascript
db.routes.find({
  $or: [{ src_airport: "SEA" }, { dst_airport: "SEA" }],
  $or: [{ "airline.name": "American Airlines" }, { airplane: "320" }],
});
```

El segundo `$or` sobrescribe al primero al construir el objeto JavaScript.

> **Importante:** Cuando se necesita utilizar el mismo operador varias veces en un mismo nivel de la consulta, se debe utilizar `$and` explícitamente para separar las expresiones.

## 6. Resumen rápido

| Operador      | Descripción                           | Equivalencia lógica |
| ------------- | ------------------------------------- | ------------------- |
| `$and`        | Todas las condiciones deben cumplirse | AND / `&&`          |
| `$or`         | Al menos una condición debe cumplirse | OR / `\|\|`         |
| AND implícito | Condiciones separadas por comas       | AND / `&&`          |

## Para recordar

- **$and:** todas las condiciones.
- **$or:** al menos una condición.
- **AND implícito:** simplifica las consultas.
- **AND explícito:** permite combinar expresiones con operadores repetidos.
- Ambos operadores reciben un arreglo de expresiones.

**Concepto clave:** `$and` exige que todas las condiciones sean verdaderas, mientras que `$or` requiere que al menos una sea verdadera.
