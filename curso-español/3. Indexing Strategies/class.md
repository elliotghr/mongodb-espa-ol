# Indexing Strategies

## Indexes and querying in MongoDB

Los indices nos permiten mejorar el rendimiento de las consultas en MongoDB al permitir un acceso más rápido a los documentos que cumplen con ciertos criterios.

Si no utilizamos indices, se recurre a un `Collection Scan`, lo que significa que MongoDB debe revisar todos los documentos de la colección para encontrar los que cumplen con los criterios de la consulta, lo cual es menos eficiente.

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/y%3A/winshare/projects/personal/MongoDB/curso-espa%C3%B1ol/Indexing%20Strategies/image.png)

Con un indice, mongoDB puede localizar rápidamente los documentos que cumplen con los criterios de la consulta sin tener que revisar todos los documentos de la colección, lo que mejora significativamente el rendimiento.

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/y%3A/winshare/projects/personal/MongoDB/curso-espa%C3%B1ol/Indexing%20Strategies/image-1.png)

La DB guarda los indices en una estructura de datos de arboles `B+ Tree`, lo que permite una búsqueda eficiente de los documentos que cumplen con los criterios de la consulta.

![B+ Tree structure](https://file%2B.vscode-resource.vscode-cdn.net/y%3A/winshare/projects/personal/MongoDB/curso-espa%C3%B1ol/Indexing%20Strategies/image-2.png)

De manera simple, las ramas del arbol representan los diferentes niveles de búsqueda, mientras que las hojas contienen los punteros a los documentos que cumplen con los criterios de la consulta.

Los arboles son listas ordenadas y faciles de editar, incluso el mantenimiento de los indices es más eficiente.

### Ejemplo de funcionamiento de un indice

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/y%3A/winshare/projects/personal/MongoDB/curso-espa%C3%B1ol/Indexing%20Strategies/image-3.png)

Gracias al uso del indice, los resultados ya están ordenados, no es necesario realizar un ordenamiento complejo adicional. Solo podemos decidir si lo queremos en orden ascendente o descendente.

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/y%3A/winshare/projects/personal/MongoDB/curso-espa%C3%B1ol/Indexing%20Strategies/image-4.png)

### Tradeoffs of indexes

Los indices mejoras nuestras lecturas pero le agregan un costo a nuestras escrituras. Entre mas indices tengamso, vamos a necesitar mas recursos de memoria RAM.  
Nuestros indices deben estar en sincronia con nuestros recursos

![Tradeoffs of indexes](https://file%2B.vscode-resource.vscode-cdn.net/y%3A/winshare/projects/personal/MongoDB/curso-espa%C3%B1ol/Indexing%20Strategies/image-5.png)

### Optimizing Indexes

- Necesitamos identificar patrones comunes en nuestras querys para poder optimizar nuestros indices y mejorar el rendimiento de las consultas, si se pueden combinar entre ellas, debemos hacerlo, así reducimos la cantidad de indices y optimizamos mejor su uso, tendremos menos consumo de recursos.

![alt text](image-6.png)

### How mongoDB retrieves data

- SELECT: Cuandos realizamos una query, lo primero que mongo hace es buscar y seleccionar el mejor índice disponible para ejecutar la consulta de manera eficiente. Si no existe un índice adecuado, mongo realizará un escaneo completo de la colección, lo que puede ser costoso en términos de rendimiento.
- FIND: Después de seleccionar el índice adecuado, mongo utiliza la estructura del índice para localizar rápidamente los documentos que cumplen con los criterios de la consulta
- WALK: Seguido de esto, mongo recupera los documentos correspondientes y aplica cualquier filtro adicional especificado en la consulta para devolver los resultados finales al usuario.

![alt text](image-7.png)

> Your job is to make sure the right indexes exist, and the planner handles the rest.

### Optimal Index vs Suboptimal Index

Cuando creamos un indice compuesto definimos el orden de los campos dentro del índice. Esto es importante porque el orden de los campos afecta la eficiencia de las consultas que pueden utilizar el índice. Un índice óptimo es aquel que coincide con los patrones de consulta más comunes y permite a MongoDB localizar los documentos de manera rápida y eficiente. Por otro lado, un índice subóptimo puede no ser utilizado por el planificador de consultas o puede requerir un escaneo adicional, lo que reduce el rendimiento.

![alt text](image-8.png)

En este ejemplo, definimos el indice como: `(color, forma, tamaño)`, si nuestras consultas más comunes buscan primero por `color` y luego por `forma`, el índice será óptimo. Sin embargo, si nuestras consultas buscan primero por `color` y luego por `tamaño`, el índice será subóptimo y no se utilizará de manera eficiente, ya que no coincide con el orden de los campos en el índice y MongoDB tendrá que hacer un ordenamiento en memoria adicional para devolver los resultados correctos.

### Covered Queries

Una consulta cubierta es aquella en la que todos los campos requeridos por la consulta están presentes en el índice, lo que permite a MongoDB satisfacer la consulta utilizando únicamente el índice sin necesidad de acceder a los documentos de la colección. Esto puede mejorar significativamente el rendimiento de las consultas, ya que se reduce la cantidad de lecturas de disco y se aprovecha al máximo la estructura del índice.

![alt text](image-9.png)

### How MongoDb retrieves data (2)

- Si no tenemos un convered query, MongoDB tendrá que acceder a los documentos de la colección para obtener los campos necesarios que no están presentes en el índice. Esto puede resultar en un mayor costo de rendimiento, ya que se incrementa la cantidad de lecturas de disco y se pierde parte de la eficiencia que proporciona un índice cubierto, este proceso se conoce como `"fetching"` de documentos desde la colección.

- Filter: MongoDB aplica los filtros de la consulta para determinar qué documentos cumplen con los criterios especificados.

- Project: MongoDB determina qué campos deben incluirse en el resultado de la consulta, aplicando la proyección especificada. Esto puede implicar la recuperación de campos adicionales desde los documentos si no están presentes en el índice.

### Explain plans and logs

MongoDb provee el método `explain()` para analizar cómo se ejecutan las consultas y cómo se utilizan los índices. Al examinar el plan de explicación, puedes determinar si una consulta está utilizando un índice de manera eficiente o si requiere un escaneo de colección. El plan de explicación incluye información sobre las etapas de ejecución de la consulta, los índices considerados y la cantidad de documentos examinados.

```js
query = { color: "Red", shape: "Circle", size: "Small" };

shapes.find(query).explain("executionStats");
```

Result:
Donde los campos más importantes son:

- `nReturned`: número de documentos devueltos por la consulta.
- `totalKeysExamined`: número total de claves del índice examinadas.
- `totalDocsExamined`: número total de documentos examinados.
- `executionStages`: detalles de las etapas de ejecución de la consulta, incluyendo si se realizó un `FETCH` desde la colección y un `IXSCAN` en el índice.
- `keysExamined`: número de claves del índice examinadas.

```js
executionStats: {
    nReturned: 31,
    totalKeysExamined: 85,
    totalDocsExamined: 85,
    executionStages: {
        stage : 'FETCH',
        filter: { size: { '$eq': "Small" } },
        nReturned: 31,
        inputStage: {
            stage: 'IXSCAN',
            indexName: 'color_1_shape_1',
            indexBounds: {
                color: [ "Red" ],
                shape: [ "Circle" ]
            },
            keysExamined: 85,
        }
    }
}
```

La relación entre `totalKeysExamined` y `totalDocsExamined` indica la eficiencia del uso del índice. Si `totalKeysExamined` es mucho mayor que `totalDocsExamined`, significa que se están examinando muchas claves del índice para encontrar los documentos coincidentes, lo que puede indicar un índice no óptimo o una consulta que no aprovecha completamente el índice.

Si en inputStage se realiza un `IXSCAN`, significa que se está utilizando un índice para buscar los documentos coincidentes. La eficiencia de la consulta dependerá de cómo se definan los índices y de cómo se estructure la consulta. Si se observa un `COLLSCAN`, significa que se está realizando un escaneo completo de la colección, lo que generalmente indica que no se está utilizando un índice de manera eficiente.

## Types of index

### Single Field Indexes

Son indices que se crean sobre un solo campo de la colección. Permiten acelerar las consultas que filtran por ese campo específico.

```js
collection.createIndex({ colour: 1 });
collection.createIndex({ shape: 1 });
// En este caso solo se va a utilizar el índice sobre el campo `colour` y el índice sobre el campo `shape` por separado.
collection.find({ colour: "Green", shape: "Triangle" });
```

## Indexes and array

## ¿Qué son?

Cuando creas un índice sobre un campo que guarda un arreglo (array), MongoDB lo convierte automáticamente en un **índice multiclave (Multikey Index)**.

En lugar de guardar una sola referencia para todo el arreglo, MongoDB crea **una entrada individual en el índice por cada elemento** que contenga el array, y todas apuntan al mismo documento.

## ¿Cómo se crean?

No requiere una sintaxis especial; se crean igual que un índice normal. MongoDB detecta si el campo es un array al momento de crearlo o cuando se inserta el primer documento con un array en ese campo.

```javascript
// Índice en un array simple (ej. tags: ["db", "nosql"])
db.coleccion.createIndex({ tags: 1 });

// Índice en un array de objetos (ej. items: [{ sku: "A1", precio: 100 }])
db.coleccion.createIndex({ "items.sku": 1 });
```

## Funcionamiento interno (Paso a paso)

1. **Desglose:** Si un documento tiene `tags: ["web", "api"]`, en el árbol del índice se guardan `"web"` y `"api"` por separado.
2. **Búsqueda:** Al buscar `{ tags: "api" }`, el motor encuentra la clave `"api"` rápidamente y ubica el documento.
3. **Deduplicación:** Si una consulta coincide con varios elementos del mismo array (ej. `{ tags: { $in: ["web", "api"] } }`), MongoDB filtra los duplicados internamente para devolver el documento **una sola vez**.

## Reglas y limitaciones clave (Para examen / entrevistas)

- **Máximo un array por índice compuesto:** En un índice de varios campos (ej. `{ a: 1, b: 1 }`), **solo uno** de los dos campos puede ser un array. Si intentas insertar un documento donde ambos son arrays, MongoDB lanzará un error.
- **No sirven para Shard Key:** Un índice multiclave no puede usarse como clave de fragmentación (sharding).
- **No permiten Covered Queries:** Como el índice desglosa los elementos por separado, MongoDB casi siempre necesita leer el documento completo para reconstruir el array original.
- **Impacto en escritura:** Si un array tiene cientos o miles de elementos, cada inserción o actualización tendrá que modificar cientos o miles de entradas en el índice (haciendo más lentas las escrituras).

## Resumen rápido

| Característica            | Detalle                                            |
| :------------------------ | :------------------------------------------------- |
| **Nombre oficial**        | Multikey Index                                     |
| **Activación**            | Automática al indexar un campo tipo array          |
| **Entradas generadas**    | 1 entrada por cada elemento del array              |
| **Restricción principal** | Solo 1 campo array permitido en índices compuestos |

## Text indexing

Los índices de texto permiten realizar búsquedas de texto completo en campos de tipo string. Son útiles para buscar palabras o frases dentro de documentos.

```javascript
// Crear un índice de texto en el campo "descripcion"
db.coleccion.createIndex({ descripcion: "text" });

// Buscar documentos que contengan la palabra "MongoDB"
db.coleccion.find({ $text: { $search: "MongoDB" } });
```

Remueve las palabras vacías (stop words) automáticamente y normaliza el texto para mejorar la búsqueda.

Organiza las palabras de forma similar a un diccionario invertido, donde cada palabra apunta a los documentos que la contienen.

Es mejor usar Atlas Search para búsquedas de texto más avanzadas y eficientes, especialmente en grandes volúmenes de datos.

### Indices TTL

Los índices TTL (Time-To-Live) permiten que los documentos se eliminen automáticamente después de un período de tiempo especificado. Son útiles para datos temporales, como sesiones de usuario o registros de eventos.

```javascript
// Crear un índice TTL que elimine documentos 3600 segundos (1 hora) después de la fecha en el campo "createdAt"
db.coleccion.createIndex({ createdAt: 1 }, { expireAfterSeconds: 3600 });
```

MongoDB revisa periódicamente los documentos y elimina aquellos que han expirado según el índice TTL.

### Compound Indexes

Los índices compuestos permiten indexar múltiples campos en un solo índice. Son útiles cuando las consultas filtran o ordenan por más de un campo.

```javascript
// Crear un índice compuesto en los campos "a" y "b"
db.coleccion.createIndex({ a: 1, b: 1 });
```

```js
collection.createIndex({ colour: 1, shape: 1 });
collection.createIndex({ shape: 1 });
collection.find({ colour: "Green", shape: "Triangle" });
```

![Compound Index Example](image-10.png)

El orden de los campos en un índice compuesto es importante. MongoDB puede utilizar eficientemente un índice compuesto para consultas que filtren por los primeros campos del índice. Por ejemplo, un índice en `{ colour: 1, shape: 1 }` se puede usar para consultas que filtren por `colour` o por `colour` y `shape`, pero no para consultas que filtren solo por `shape`.

Un indice puede funcionar para consultas que filtren por los primeros campos del índice, pero no necesariamente para consultas que filtren solo por los campos que aparecen más adelante en el índice.

Ejemplo de Supported Queries con un índice compuesto:

![alt text](image-11.png)

Ejemplo de consultas que no son soportadas eficientemente por un índice compuesto:

![alt text](image-12.png)

### ESR (Equality, Sort, Range)

La regla **ESR** es la guía estándar para decidir **en qué orden colocar los campos dentro de un índice compuesto**. Seguir este orden garantiza que MongoDB filtre y ordene los datos usando el índice de la manera más rápida posible, evitando ordenar en memoria.

![alt text](image-13.png)

#### El orden correcto de los campos

1. **E**quality (Igualdad) -> Primero

Campos donde buscas un valor exacto (`=`, `$eq`, `$in`).

- **¿Por qué van primero?** Reducen drásticamente la cantidad de documentos candidatos desde el inicio del recorrido en el árbol del índice.
- _Ejemplo:_ `{ estado: "activo" }`

2. **S**ort (Ordenamiento) -> Segundo

Campos que usas en el `.sort()`.

- **¿Por qué van segundos?** Al ir justo después de las igualdades, los resultados que pasan el primer filtro **ya vienen ordenados** dentro del índice. Esto evita que MongoDB tenga que hacer un _Blocking Sort_ en memoria (que consume RAM y tiene un límite de 100 MB).
- _Ejemplo:_ `.sort({ fecha: -1 })`

3. **R**ange (Rango) -> Al final

Campos con filtros de rango o desigualdad (`$gt`, `$gte`, `$lt`, `$lte`, `$ne`, `$regex`).

- **¿Por qué van al final?** Un filtro de rango devuelve múltiples valores dispersos, lo que "rompe" el orden natural de los campos que vengan después de él.
- _Ejemplo:_ `{ precio: { $gte: 500 } }`

![alt text](image-15.png)

## Ejemplo práctico paso a paso

Imagina que tienes esta consulta frecuente en tu aplicación:

```javascript
db.pedidos.find({
  estado: "enviado",          // Equality (Igualdad)
  total: { \$gt: 1000 }        // Range (Rango)
}).sort({
  fechaCreacion: -1           // Sort (Ordenamiento)
})
```

### ❌ Índice mal ordenado (`E -> R -> S`)

`db.pedidos.createIndex({ estado: 1, total: 1, fechaCreacion: -1 })`

- **Problema:** Como `total` es un rango y va antes que `fechaCreacion`, MongoDB no puede usar el índice para ordenar y tendrá que ordenar los resultados manualmente en memoria (`SORT` stage en `explain()`).

### ✅ Índice óptimo (`E -> S -> R`)

`db.pedidos.createIndex({ estado: 1, fechaCreacion: -1, total: 1 })`

- **Resultado:** MongoDB filtra los `"enviado"`, los lee ya ordenados por `fechaCreacion` y sobre eso aplica el filtro de `total > 1000`.

### Notas y excepciones importantes

- **El operador `$in`:** Si usas `$in` con pocos valores para filtrar, actúa como **Equality (E)**. Sin embargo, si usas `$in` junto con un `.sort()`, MongoDB a veces lo trata como un **Range (R)** y puede requerir ordenar en memoria.
- **Dirección del Sort:** En índices compuestos, la dirección (`1` o `-1`) debe coincidir exactamente con la del `.sort()` o ser exactamente inversa (ej. `{ a: 1, b: -1 }` sirve para `.sort({ a: 1, b: -1 })` y para `.sort({ a: -1, b: 1 })`, pero **no** para `.sort({ a: 1, b: 1 })`).
- **Verificación:** Siempre confirma que tu índice funciona ejecutando `.explain("executionStats")` y verificando que aparezca `IXSCAN` y **no** aparezca una etapa `SORT` en memoria.

Esto es una guia, no una regla universal. Siempre revisa el comportamiento de tus índices con `.explain()` para asegurarte de que MongoDB los está utilizando de la manera esperada.

También es preferible iniciar el indice con el campo de menor cardinalidad, es decir, aquel que tiene menos valores distintos. Esto ayuda a que el índice sea más selectivo desde el principio y mejore el rendimiento de las consultas. Pero no siempre es posible o necesario, y la prioridad principal sigue siendo seguir la regla `E -> S -> R` para maximizar la eficiencia del índice. Además de la regla de negocio, considera siempre la selectividad y el patrón de acceso de tus consultas para diseñar índices efectivos.

## Transactions and ACID

