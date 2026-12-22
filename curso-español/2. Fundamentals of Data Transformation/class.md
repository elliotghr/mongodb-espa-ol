# Fundamentals of Data Transformation

## CRUD

![alt text](image.png)

### CRUD example

![alt text](image-1.png)

## Agregaciones en MongoDB

Las **agregaciones en MongoDB son operaciones avanzadas que procesan múltiples documentos para transformarlos, agruparlos y devolver resultados calculados**.

A diferencia de las consultas básicas (`find`) que solo filtran y devuelven documentos individuales, las agregaciones permiten realizar análisis de datos complejos directamente dentro de la base de datos (similares a `GROUP BY`, `JOIN` y funciones matemáticas en SQL).

El mecanismo principal para utilizarlas es el **Aggregation Pipeline (Tubería de Agregación)**, el cual funciona como una línea de ensamblaje industrial.

---

## ¿Cómo funciona el Aggregation Pipeline?

Los documentos de una colección entran a una tubería compuesta por **etapas secuenciales**. Cada etapa realiza una operación específica y pasa el resultado modificado a la etapa siguiente hasta generar el informe final.

```text
[ Colección ] ➔ [ Etapa 1: Filtrar ] ➔ [ Etapa 2: Agrupar ] ➔ [ Etapa 3: Ordenar ] ➔ [ Resultado Final ]
```

---

## Las etapas más utilizadas (`Stages`)

Para construir estas tuberías en el método `db.collection.aggregate([])`, se utiliza un arreglo de objetos donde cada uno representa una etapa:

- **`$match`**: Filtra los documentos para que solo pasen los que cumplen ciertas condiciones (equivalente al `WHERE` en SQL).
- **`$group`**: Agrupa los documentos por una clave común y permite calcular sumas, promedios o conteos (equivalente a `GROUP BY`).
- **`$project`**: Selecciona, renombra o descarta campos, modelando la estructura final del documento.
- **`$sort`**: Ordena los documentos resultantes de forma ascendente o descendente.
- **`$lookup`**: Realiza una unión (join) con otra colección para traer datos relacionados.
- **`$unwind`**: Descompone un campo que contiene un arreglo (array) creando un documento individual por cada elemento del arreglo.

---

## Ejemplo Práctico

Imagina que tienes una colección de `ventas` y quieres calcular los **ingresos totales de la categoría "Electrónica"**, ordenados de mayor a menor. La agregación se vería así:

```javascript
db.ventas.aggregate([
  // Etapa 1: Filtrar solo los productos de Electrónica
  { $match: { categoria: "Electrónica" } },

  // Etapa 2: Agrupar por producto y sumar sus ventas totales
  {
    $group: {
      _id: "$producto",
      totalVendido: { sum: "total" },
    },
  },

  // Etapa 3: Ordenar el resultado por totalVendido de mayor a menor
  { $sort: { totalVendido: -1 } },
]);
```

---

## ¿Para qué se utilizan principalmente?

- **Analítica y reportería**: Obtener promedios, valores máximos, mínimos y totales en tiempo real.
- **Transformación de datos**: Reestructurar formatos JSON complejos o anidados para entregárselos limpios a una aplicación web o móvil.
- **Cruzar colecciones**: Combinar datos de diferentes fuentes sin necesidad de realizar múltiples consultas desde el código del backend.

## Funciones comunes de agregación

![alt text](image-2.png)

## Equivalencias entre Aggregation Stages y consultas `find()`

Cuando se realizan consultas sencillas en MongoDB, el motor suele optimizar internamente las operaciones básicas. Esta tabla muestra cómo mapear las etapas del pipeline de agregación (`Aggregation Stages`) con sus equivalentes directos usando métodos tradicionales `find()`:

| Aggregation Stage (Etapa)     | Find Query Equivalent (Equivalente en find) | Propósito Principal                                        |
| :---------------------------- | :------------------------------------------ | :--------------------------------------------------------- |
| `{ $match: filterQueryDoc }`  | `find( filterQueryDoc )`                    | Filtrar documentos basados en criterios específicos.       |
| `{ $project: projectionDoc }` | `find({}, projectionDoc )`                  | Incluir, excluir o transformar campos en el resultado.     |
| `{ $sort: orderDoc }`         | `find().sort( orderDoc )`                   | Ordenar los documentos de manera ascendente o descendente. |
| `{ $limit: numberInt }`       | `find().limit( numberInt )`                 | Restringir el número máximo de documentos devueltos.       |

## 💡 Buenas Prácticas

- **Combinación eficiente:** Al igual que encadenas métodos en consultas comunes (`db.coleccion.find().sort().limit()`), en un pipeline de agregación debes colocarlos como elementos secuenciales dentro del arreglo: `db.coleccion.aggregate([ { $match: ... }, { $sort: ... }, { $limit: ... } ])`.
- **Regla del Filtro Temprano:** Coloca siempre `$match` al principio de tu pipeline. Esto reduce el número de documentos antes de pasar a etapas que consumen más memoria como `$project` o `$sort`.
- Aunque las agregaciones sean potentes, si una operacíón find es suficiente, es mejor optar por la alternativa find

---

## Etapa de Agregación: `$set`

La etapa **`$set`** (introducida en MongoDB 4.2) se utiliza dentro de un Aggregation Pipeline para **agregar nuevos campos o modificar campos existentes** en los documentos que pasan por esa etapa.

> 💡 **Nota histórica:** `$set` es un alias exacto de la etapa **`$addFields`**. Ambas hacen exactamente lo mismo, pero `$set` se prefiere actualmente por ser más legible y familiar si vienes de usar el operador de actualización `$set`.

## ¿Por qué usar `$set`?

A diferencia de `$project` (que te obliga a listar explícitamente **todos** los campos que quieres conservar y cuáles descartar), **`$set` mantiene intactos todos los campos originales del documento** y solo se concentra en los que deseas añadir o cambiar. Esto hace que tus pipelines sean mucho más limpios y fáciles de mantener.

## Sintaxis Básica

```javascript
{
  $set: {
    "nombreDelCampo": <expresión_o_valor>,
    "otroCampo": <expresión_o_valor>
  }
}
```

## Casos de Uso Comunes (Ejemplos Prácticos)

### 1. Agregar un campo calculado (Suma/Multiplicación)

Imagina que tienes un documento de un producto con `precio` y `cantidad`. Quieres calcular el subtotal sin alterar el resto de la información:

```javascript
db.inventario.aggregate([
  {
    $set: {
      subtotal: { $multiply: ["$precio", "$cantidad"] },
    },
  },
]);
```

- **Resultado:** El documento de salida conservará el ID, nombre, precio, cantidad, etc., y tendrá un nuevo campo llamado `subtotal`.

### 2. Modificar o sobrescribir un campo existente

Si el nombre del campo que pones dentro de `$set` ya existe en el documento original, MongoDB **reemplazará** su valor con el nuevo cálculo.

```javascript
db.usuarios.aggregate([
  {
    $set: {
      // Convierte el texto del correo a minúsculas y sobrescribe el campo original
      correo: { $toLower: "$correo" },
    },
  },
]);
```

### 3. Crear campos estáticos o banderas

Puedes asignar valores fijos directamente (como strings, booleanos o números) para categorizar documentos en el flujo:

```javascript
db.pedidos.aggregate([
  { $match: { completado: true } },
  {
    $set: {
      procesadoPor: "Sistema Automático",
      requiereRevision: false,
    },
  },
]);
```

---

# Etapa de Agregación: `$group`

La etapa **`$group`** es una de las herramientas más potentes del Aggregation Pipeline. Se utiliza para **separar los documentos en grupos según una clave o criterio específico, realizar cálculos acumulativos** en cada grupo y devolver un único documento resumen por cada grupo.

> 📊 **Equivalencia en SQL:** Es el equivalente directo a la cláusula `GROUP BY` junto con funciones de agregación como `SUM()`, `AVG()`, `COUNT()`, `MAX()` o `MIN()`.

## Estructura y Sintaxis Básica

La etapa `$group` tiene una restricción obligatoria: **siempre debes definir un campo `_id`**. Este campo determina el criterio por el cual se agruparán los documentos.

```javascript
{
  $group: {
    _id: <expresión_para_agrupar>, // Criterio de agrupación (Obligatorio)
    nombreCampoSalida1: { <operador_acumulador>: <expresión1> },
    nombreCampoSalida2: { <operador_acumulador>: <expresión2> }
  }
}
```

_Nota:_ Si deseas agrupar **todos los documentos de la colección en un solo bloque** para sacar un total general, debes asignar `_id: null`.

## Operadores Acumuladores Más Comunes

Dentro de un `$group`, no puedes usar operaciones matemáticas simples de forma directa; debes utilizar **operadores acumuladores**:

- **`$sum`**: Suma los valores numéricos. También sirve para contar documentos si sumas `1`.
- **`$avg`**: Calcula el promedio aritmético de los valores numéricos.
- **`$min` / `$max`**: Encuentra el valor más bajo o más alto del grupo.
- **`$push`**: Agrupa los valores de los documentos en un arreglo (array), conservando duplicados.
- **`$addToSet`**: Agrupa los valores en un arreglo, pero **elimina elementos duplicados** (crea un conjunto de valores únicos).

## Ejemplos Prácticos

### 1. Agrupar por Categoría y Calcular Estadísticas (Totales y Promedios)

Imagina una colección de `productos`. Queremos saber cuántos productos hay por categoría, el inventario total y el precio promedio de cada una:

```javascript
db.productos.aggregate([
  {
    $group: {
      _id: "$categoria", // Agrupa por el campo categoría
      totalProductos: { $sum: 1 }, // Cuenta cuántos documentos hay en el grupo
      inventarioTotal: { $sum: "$stock" }, // Suma el campo "stock" de todos los productos del grupo
      precioPromedio: { $avg: "$precio" }, // Saca el promedio del campo "precio"
    },
  },
]);
```

### 2. Calcular un Total General (Sin agrupar por categorías)

Si necesitas saber el dinero total invertido en todo el inventario de la tienda, agrupas usando `null`:

```javascript
db.productos.aggregate([
  {
    $group: {
      _id: null, // Junta absolutamente todos los documentos
      granTotalVendido: { $sum: "$totalVenta" },
    },
  },
]);
```

### 3. Crear Listas de Valores Únicos (`$addToSet`)

Imagina una colección de `ventas` donde quieres ver qué clientes únicos compraron en cada sucursal:

```javascript
db.ventas.aggregate([
  {
    $group: {
      _id: "$sucursal",
      clientesUnicos: { $addToSet: "$clienteId" }, // Crea un arreglo con IDs de clientes sin repetir
    },
  },
]);
```

## ⚠️ Reglas Importantes de Memoria en `$group`

1.  **Límite de 100 MB:** La etapa `$group` procesa los datos en la memoria RAM del servidor. Si el volumen de datos agrupados supera los 100 MB, MongoDB arrojará un error.
2.  **Solución:** Si manejas millones de registros, debes activar la opción `allowDiskUse: true` en tu agregación para que MongoDB use el disco duro como apoyo:
    ```javascript
    db.ventas.aggregate([...], { allowDiskUse: true })
    ```
3.  **Filtrado previo:** Coloca siempre un `$match` antes del `$group` para reducir la cantidad de documentos que entran a la memoria.

---

# Etapa de Agregación: `$unwind`

La etapa **`$unwind`** se utiliza exclusivamente para trabajar con campos que contienen **arreglos (arrays)**. Su función principal es **descomponer u "oxigenar" un arreglo dentro de un documento, creando un documento individual por cada elemento del arreglo**.

Si un documento tiene un arreglo con 3 elementos, después de pasar por `$unwind`, obtendrás 3 documentos independientes. Cada uno de estos nuevos documentos será una copia exacta del original, pero en el campo del arreglo tendrá únicamente **un elemento individual**.

## ¿Para qué se utiliza?

MongoDB no permite realizar operaciones de agregación complejas (como agrupar, filtrar o sumar) directamente sobre los elementos internos de un arreglo. Con `$unwind` puedes "aplanar" la estructura para:

1. **Contar o sumar** elementos que están dentro de listas.
2. **Filtrar** documentos basados en un valor específico dentro de su arreglo sin arrastrar los demás elementos de la lista.
3. **Preparar los datos** antes de realizar una unión con `$lookup`.

## Representación Visual (Concepto)

**Documento Original:**

```json
{ "_id": 1, "cliente": "Carlos", "productos": ["Laptop", "Mouse"] }
```

**Resultado después de `{ $unwind: "$productos" }`:**

```json
{ "_id": 1, "cliente": "Carlos", "productos": "Laptop" }
{ "_id": 1, "cliente": "Carlos", "productos": "Mouse" }
```

## Sintaxis y Ejemplos Prácticos

### 1. Sintaxis Básica (Por defecto)

Solo necesitas pasar el nombre del campo del arreglo antecedido por el signo `$`.

```javascript
db.pedidos.aggregate([{ $unwind: "$items" }]);
```

### 2. Ejemplo Avanzado: Calcular el total de productos vendidos

Imagina que tienes una colección de `ventas` donde cada documento tiene un arreglo de `productos` y quieres saber cuántas unidades totales se han vendido de cada producto en toda la tienda.

```javascript
db.ventas.aggregate([
  // Etapa 1: Descomponer el arreglo de productos
  { $unwind: "$productos" },

  // Etapa 2: Ahora que son documentos individuales, agrupamos por el nombre del producto
  {
    $group: {
      _id: "$productos.nombre",
      totalUnidadesVendidas: { $sum: "$productos.cantidad" },
    },
  },
]);
```

## 🛠️ Opciones de Configuración Avanzadas

A partir de MongoDB 3.2, puedes pasar un objeto de configuración a `$unwind` para manejar casos especiales (arreglos vacíos o nulos).

````javascript
{
  $unwind: {
    path: "<ruta_del_campo>",
    includeArrayIndex: "<nombre_campo_indice>", // Opcional
    preserveNullAndEmptyArrays: <booleano>       // Opcional
  }
}
### Comportamiento de las opciones:
* **`path`**: La ruta del campo del arreglo (ej. `"$productos"`).
* **`includeArrayIndex`**: Te crea un campo nuevo que guarda la **posición original (índice 0, 1, 2...)** que tenía el elemento dentro del arreglo antes de ser descompuesto. Muy útil si el orden de la lista importa.
* **`preserveNullAndEmptyArrays`**:
  * **Por defecto (`false`):** Si un documento tiene el arreglo vacío `[]`, es `null` o no tiene el campo, `$unwind` **lo elimina por completo** del resultado.
  * **Si lo activas (`true`):** Conserva el documento en el resultado final, dejando el campo del arreglo como `null` o vacío. Evita que pierdas registros en reportes.

#### Ejemplo usando opciones:
```javascript
db.usuarios.aggregate([
  {
    $unwind: {
      path: "$hobbies",
      includeArrayIndex: "posicion_hobby",
      preserveNullAndEmptyArrays: true // No borra a los usuarios que no tienen hobbies
    }
  }
])
````

---

# Etapa de Agregación: `$lookup`

La etapa **`$lookup`** se utiliza para **realizar un cruce de datos (join) entre dos colecciones** dentro de la misma base de datos. Permite combinar documentos de una colección "A" (colección de origen) con documentos de una colección "B" (colección externa) basándose en un campo común.

> 🔗 **Equivalencia en SQL:** Es el equivalente directo a un `LEFT OUTER JOIN`. Si un documento de la colección origen no encuentra coincidencia en la externa, el documento se conserva y el resultado del cruce vendrá vacío.

## Estructura y Sintaxis Básica (Cruce Simple)

En su forma más común, `$lookup` realiza una comparación de igualdad directa entre un campo local y uno externo:

```javascript
{
  \$lookup: {
    from: "coleccion_externa",    // La colección con la que te quieres unir
    localField: "campo_local",      // El campo clave en la colección actual
    foreignField: "campo_externo",  // El campo clave en la colección externa
    as: "nombre_campo_salida"       // El nombre del nuevo arreglo que contendrá los resultados
  }
}
```

> ⚠️ **Regla de Oro:** El resultado de un `$lookup` **siempre es un arreglo (array)**, incluso si MongoDB solo encuentra una única coincidencia.

## Representación Visual (Concepto)

Imagina dos colecciones: `pedidos` y `clientes`.

**Colección `pedidos` (Origen):**

```json
{ "_id": 101, "producto": "Teclado", "clienteId": 99 }
```

**Colección `clientes` (Externa):**

```json
{ "_id": 99, "nombre": "Ana López", "pais": "México" }
```

**Resultado después de aplicar `$lookup`:**

```json
{
  "_id": 101,
  "producto": "Teclado",
  "clienteId": 99,
  "datos_cliente": [{ "_id": 99, "nombre": "Ana López", "pais": "México" }]
}
```

## Ejemplos Prácticos

### 1. Cruce Básico y Limpieza con `$unwind`

Como el resultado de un `$lookup` es un arreglo, es una práctica estándar colocar una etapa **`$unwind`** inmediatamente después para "aplanar" el resultado si sabes que la relación es de 1 a 1 (un pedido pertenece a un solo cliente).

```javascript
db.pedidos.aggregate([
  // Etapa 1: Traer los datos del cliente
  {
    \$lookup: {
      from: "clientes",
      localField: "clienteId",
      foreignField: "_id",
      as: "infoCliente"
    }
  },
  // Etapa 2: Convertir el arreglo "infoCliente" en un objeto directo
  {
    \$unwind: "\$infoCliente"
  }
])
```

### 2. Cruce Avanzado con Condiciones Personalizadas (`Pipeline` interno)

A partir de MongoDB 3.6, puedes usar una sintaxis avanzada que te permite definir variables (`let`) y ejecutar un pipeline completo de agregación **dentro** de la colección externa antes de traer los datos. Esto evita traer documentos innecesarios.

```javascript
db.clientes.aggregate([
  {
    \$lookup: {
      from: "pedidos",
      let: { id_cliente: "\$_id" }, // Define variable con el ID del cliente actual
      pipeline: [
        {
          \$match: {
            \$expr: {
              \$and: [
                { \$eq: [ "\$clienteId", "\$\$id_cliente" ] }, // Compara campos
                { \$eq: [ "\$estado", "completado" ] }       // Filtra solo pedidos completados
              ]
            }
          }
        },
        { \$sort: { fecha: -1 } }, // Ordena los pedidos del cliente
        { \$limit: 3 }             // Trae solo los últimos 3 pedidos
      ],
      as: "ultimosPedidosCompletados"
    }
  }
])
```

## ⚡ Rendimiento y Buenas Prácticas con `$lookup`

1. **¡Usa Índices Obligatoriamente!**: Para que un `$lookup` sea rápido, el campo definido en **`foreignField`** (el de la colección externa) **debe tener un índice creado**. Si no lo tiene, MongoDB hará un escaneo completo (`COLLSCAN`) de la colección externa por cada documento de la colección origen, destruyendo el rendimiento del servidor.
2. **Filtra antes de unir**: Nunca coloques un `$lookup` al inicio del pipeline si puedes evitarlo. Usa `$match` primero para reducir los documentos de origen al mínimo y así hacer menos operaciones de cruce.

---

# Etapa de Agregación: `$out`

La etapa **`$out`** se utiliza para **guardar el resultado final de un Aggregation Pipeline directamente en una colección** dentro de la base de datos. En lugar de devolver los documentos a tu aplicación cliente (como Node.js, Python o MongoDB Compass), MongoDB escribe los datos en la colección que tú le indiques.

> ⚠️ **Regla Crítica:** `$out` debe ser **siempre la última etapa** de tu pipeline de agregación. Cualquier etapa que coloques después de `$out` será completamente ignorada.

## ¿Cómo funciona tras bambalinas? (Comportamiento Atómico)

Es vital entender que `$out` maneja un comportamiento destructivo controlado:

1. **Si la colección de destino no existe:** MongoDB la crea automáticamente y guarda los documentos.
2. **Si la colección de destino ya existe:**
   - MongoDB crea una colección temporal en segundo plano para escribir los resultados.
   - Si la agregación termina con éxito, **reemplaza por completo** la antigua colección con la nueva (hace un _drop_ de la anterior).
   - Este proceso es **atómico**: si la agregación falla a mitad de camino, la colección original no se borra ni se modifica.

## Sintaxis Básica

A partir de MongoDB 4.4, puedes pasar tanto un string con el nombre de la colección (si está en la misma base de datos) o un objeto si quieres especificar otra base de datos.

### En la misma Base de Datos:

```javascript
{ \$out: "nombre_coleccion_destino" }
```

### En una Base de Datos Diferente:

```javascript
{
  \$out: {
    db: "nombre_otra_bd",
    coll: "nombre_coleccion_destino"
  }
}
```

## Ejemplo Práctico: Generar un Reporte Histórico Diario

Imagina que tienes una colección masiva de `ventas` en tiempo real y quieres crear un proceso automático que calcule los totales por sucursal del día de ayer y los guarde en una colección limpia llamada `reporte_ventas_sucursal`:

```javascript
db.ventas.aggregate([
  // Etapa 1: Filtrar solo las ventas de ayer
  {
    \$match: {
      fecha: {
        \$gte: ISODate("2026-11-03T00:00:00Z"),
        \$lt: ISODate("2026-11-04T00:00:00Z")
      }
    }
  },

  // Etapa 2: Agrupar por sucursal y sumar los totales
  {
    \$group: {
      _id: "\$sucursal",
      ingresosTotales: { \$sum: "\$total" },
      cantidadTransacciones: { \$sum: 1 }
    }
  },

  // Etapa 3: Renombrar el ID y estructurar el reporte final
  {
    \$project: {
      _id: 0,
      sucursal: "\$_id",
      ingresosTotales: 1,
      cantidadTransacciones: 1,
      fechaReporte: { \$literal: new Date("2026-11-03") }
    }
  },

  // Etapa 4: Guardar los resultados reemplazando la colección de reportes
  { \$out: "reporte_ventas_sucursal" }
])
```

## 🛑 Limitaciones Importantes de `$out`

1. **Reemplazo Total:** No sirve para actualizar registros existentes paso a paso o añadir (_append_) datos; borra lo que había en la colección destino y pone el nuevo resultado.
2. **Restricción de Índices:** Al reemplazar por completo la colección, los índices existentes en la colección de destino **se pierden**. Deberás recrear los índices en la nueva colección cada vez que ejecutes el `$out`.
3. **Bloqueo de base de datos:** Durante la fase final de reemplazo, puede congelar brevemente las consultas hacia esa colección.

## 🆚 Alternativa moderna: `$out` vs `$merge`

Si encuentras que `$out` es muy agresivo porque borra todo, MongoDB introdujo **`$merge`** en la versión 4.2.

| Característica       | `$out`                                                                             | `$merge`                                                                                     |
| :------------------- | :--------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------- |
| **Comportamiento**   | **Reemplaza por completo** la colección destino.                                   | **Modifica de forma incremental** (puede insertar nuevos o actualizar existentes).           |
| **Conserva Índices** | No (los borra todos al recrear la colección).                                      | Sí (no toca los índices de la colección destino).                                            |
| **Uso ideal**        | Creación de reportes limpios desde cero, tablas temporales o respaldos procesados. | Actualización de páneles analíticos continuos (_Data Warehouses_) e integraciones continuas. |
