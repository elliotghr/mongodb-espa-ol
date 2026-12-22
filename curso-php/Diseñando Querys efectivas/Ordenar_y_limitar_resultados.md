# MongoDB: Ordenar y limitar resultados

MongoDB permite ordenar y limitar los resultados de una consulta mediante los métodos de cursor `sort()` y `limit()`.

## 1. Cursor en MongoDB

Un **cursor** es un puntero al conjunto de resultados de una consulta.

El método `find()` devuelve un cursor que permite encadenar métodos para manipular los resultados antes de devolverlos al cliente.

```javascript
db.collection.find().sort().limit();
```

## 2. Ordenar resultados (sort)

El método `sort()` permite ordenar los documentos según uno o varios campos.

**Sintaxis:**

```javascript
db.collection.find(filter).sort({ field: order });
```

**Tipos de ordenamiento:**

| Valor | Orden       | Ejemplo            |
| ----- | ----------- | ------------------ |
| `1`   | Ascendente  | A-Z, menor a mayor |
| `-1`  | Descendente | Z-A, mayor a menor |

**Ejemplo:** ordenar alfabéticamente las empresas de música.

```javascript
db.companies
  .find({
    category_code: "music",
  })
  .sort({ name: 1 });
```

**Ordenar por múltiples campos:**

```javascript
db.companies
  .find({
    category_code: "music",
  })
  .sort({
    number_of_employees: -1,
    name: 1,
  });
```

Primero ordena por número de empleados de mayor a menor y, en caso de empate, por nombre de forma ascendente.

> **Importante:** Por defecto, MongoDB utiliza una comparación binaria de cadenas, por lo que las mayúsculas se ordenan antes que las minúsculas. Este comportamiento puede modificarse mediante `collation()`.

## 3. Limitar resultados (limit)

El método `limit()` permite establecer el número máximo de documentos que devuelve una consulta.

**Sintaxis:**

```javascript
db.collection.find(filter).limit(number);
```

**Ejemplo:** obtener únicamente tres empresas de música.

```javascript
db.companies
  .find({
    category_code: "music",
  })
  .limit(3);
```

**Ventaja:** reduce la cantidad de datos transferidos y procesados por la aplicación.

## 4. Combinar sort() y limit()

Ambos métodos pueden combinarse para obtener resultados ordenados y limitados.

**Ejemplo:** obtener las tres empresas de música con mayor número de empleados.

```javascript
db.companies
  .find({
    category_code: "music",
  })
  .sort({
    number_of_employees: -1,
  })
  .limit(3);
```

## 5. Utilizar proyecciones

Las proyecciones permiten especificar qué campos queremos recibir en los resultados.

**Ejemplo:** mostrar únicamente el nombre y número de empleados de las tres empresas anteriores.

```javascript
db.companies
  .find({ category_code: "music" }, { name: 1, number_of_employees: 1, _id: 0 })
  .sort({
    number_of_employees: -1,
  })
  .limit(3);
```

En una proyección:

- `1`: incluye el campo.
- `0`: excluye el campo.
- `_id` se incluye por defecto, salvo que se excluya explícitamente.

## 6. Resumen rápido

| Método o concepto     | Función                                         |
| --------------------- | ----------------------------------------------- |
| `find()`              | Consulta documentos y devuelve un cursor        |
| `sort()`              | Ordena los resultados                           |
| `sort({ field: 1 })`  | Orden ascendente                                |
| `sort({ field: -1 })` | Orden descendente                               |
| `limit(n)`            | Limita el número de resultados                  |
| Proyección            | Selecciona los campos que se devuelven          |
| Cursor                | Permite recorrer los resultados de una consulta |

## Para recordar

- **Orden ascendente:** `.sort({ field: 1 })`.
- **Orden descendente:** `.sort({ field: -1 })`.
- **Limitar resultados:** `.limit(n)`.
- **Obtener un Top 3:** `.sort({ field: -1 }).limit(3)`.
- **Buena práctica:** limitar los resultados y devolver únicamente los campos necesarios.

**Concepto clave:** `sort()` controla el orden de los documentos, `limit()` controla la cantidad de documentos y las proyecciones controlan los campos que se devuelven.
