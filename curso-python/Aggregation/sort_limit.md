# MongoDB: Etapas de agregación $sort y $limit

Las etapas `$sort` y `$limit` permiten ordenar y limitar los documentos dentro de un Aggregation Pipeline. Al combinarlas, podemos obtener los valores más altos o más bajos de un conjunto de datos.

## 1. Etapa $sort

Ordena los documentos según el valor de uno o varios campos y los envía a la siguiente etapa del pipeline.

**Sintaxis:**

```javascript
{
  $sort: {
    campo: orden;
  }
}
```

| Valor | Descripción                       |
| ----- | --------------------------------- |
| `1`   | Orden ascendente (menor a mayor)  |
| `-1`  | Orden descendente (mayor a menor) |

**Ejemplo:** ordenar códigos postales por población de mayor a menor.

```javascript
db.zips.aggregate([{ $sort: { pop: -1 } }]);
```

Permite ordenar números, cadenas de texto, fechas y timestamps.

## 2. Etapa $limit

Limita la cantidad de documentos que pasan a la siguiente etapa del pipeline.

Recibe un número entero positivo.

**Sintaxis:**

```javascript
{
  $limit: cantidad;
}
```

**Ejemplo:** obtener únicamente cinco documentos.

```javascript
db.zips.aggregate([{ $limit: 5 }]);
```

## 3. Combinar $sort y $limit

### Obtener los cinco códigos postales con mayor población (Top 5)

```javascript
db.zips.aggregate([{ $sort: { pop: -1 } }, { $limit: 5 }]);
```

### Obtener los cinco códigos postales con menor población (Bottom 5)

```javascript
db.zips.aggregate([{ $sort: { pop: 1 } }, { $limit: 5 }]);
```

### Flujo de ejecución

```text
Colección zips
       │
       ▼
     $sort
Ordenar por población
       │
       ▼
     $limit
Conservar 5 documentos
       │
       ▼
 Resultado final
```

## 4. Importancia del orden de las etapas

El orden de las etapas afecta directamente el resultado del pipeline.

**Correcto:**

```javascript
db.zips.aggregate([{ $sort: { pop: -1 } }, { $limit: 5 }]);
```

**Incorrecto para obtener un Top 5:**

```javascript
db.zips.aggregate([{ $limit: 5 }, { $sort: { pop: -1 } }]);
```

| Orden              | Resultado                                               |
| ------------------ | ------------------------------------------------------- |
| `$sort` → `$limit` | Obtiene los cinco documentos con mayor población        |
| `$limit` → `$sort` | Selecciona cinco documentos y posteriormente los ordena |

## 5. Combinar $match, $sort y $limit

**Ejemplo:** obtener los cinco códigos postales con mayor población de California.

```javascript
db.zips.aggregate([
  { $match: { state: "CA" } },
  { $sort: { pop: -1 } },
  { $limit: 5 },
]);
```

1. `$match`: filtra los documentos de California.
2. `$sort`: ordena por población de mayor a menor.
3. `$limit`: conserva los cinco primeros documentos.

## 6. Aggregation con PyMongo

```python
pipeline = [
    {"$match": {"state": "CA"}},
    {"$sort": {"pop": -1}},
    {"$limit": 5}
]

cursor = db["zips"].aggregate(pipeline)

for document in cursor:
    print(document)
```

## 7. Resumen rápido

| Expresión                     | Función                               |
| ----------------------------- | ------------------------------------- |
| `$sort: { pop: 1 }`           | Orden ascendente                      |
| `$sort: { pop: -1 }`          | Orden descendente                     |
| `$limit: 5`                   | Limita a cinco documentos             |
| `$sort` → `$limit`            | Obtiene los valores más altos o bajos |
| `$match` → `$sort` → `$limit` | Filtra, ordena y limita               |

## Para recordar

- **$sort:** ordena los documentos.
- **$limit:** restringe la cantidad de documentos.
- **Top N:** orden descendente (`-1`) seguido de `$limit`.
- **Bottom N:** orden ascendente (`1`) seguido de `$limit`.
- **Rendimiento:** colocar `$match` al inicio cuando sea posible y utilizar índices adecuados.
- **Persistencia:** estas etapas no modifican los documentos originales.
- **Orden:** ordenar antes de limitar para obtener los valores más altos o bajos de toda la colección.

**Concepto clave:** `$sort` determina el orden de los documentos y `$limit` determina cuántos continúan en el pipeline.

> **Nota:** La transcripción menciona tanto tres como cinco documentos. Se utiliza cinco en los ejemplos para mantener la consistencia.


![alt text](image-5.png)

![alt text](image-6.png)