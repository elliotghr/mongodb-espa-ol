# MongoDB Overview + Atlas

## ¿Qué es MONGO DB?

![alt text](image.png)

Es una solucion moderna porque soporta desde transacciones, motores de búsqueda, busqueda de vectores, soporte de IA, hasta escalabilidad horizontal y alta disponibilidad.

---

## Documentos

A diferencia de una base de datos relacional, en MongoDB intentamos tener todos los datos en un solo documento siempre que sea posible.

Un documento en MongoDB es una unidad de datos que se almacena en formato `BSON` (una extensión binaria de JSON). Un BSON, a comparación de JSON, permite almacenar tipos de datos adicionales y es más eficiente en términos de almacenamiento y procesamiento.

Cada documento contiene pares clave-valor y puede tener una estructura flexible, lo que permite almacenar datos complejos y anidados sin necesidad de un esquema fijo, además de ser fácilmente extensible a medida que cambian los requisitos de la aplicación.

### Campo `_id`

Todo documento en MongoDB debe tener un campo `_id` que actúe como identificador único dentro de la colección. Este campo garantiza que cada documento pueda ser referenciado de manera inequívoca y facilita la gestión de los datos dentro de la base de datos, este puede contener cualquier formato mientras sea único dentro de la colección y compatible con los requisitos de MongoDB.

#### Tipos de Datos Aceptados en `_id` de MongoDB

En MongoDB, el campo `_id` es extremadamente flexible y acepta **cualquier tipo de dato BSON**, con solo dos excepciones estrictas: **no se permiten arreglos (arrays)** ni **expresiones regulares**.

##### 📌 Tipos de Datos Permitidos

- **ObjectId:** El tipo por defecto generado automáticamente por MongoDB. Tiene un tamaño de 12 bytes (24 caracteres hexadecimales).
- **Cadenas de texto (String):** Útil para identificadores personalizados como correos electrónicos, nombres de usuario o UUIDs (ej. `"usuario_123"`).
- **Números:** Soporta enteros de 32 bits (`int`), enteros de 64 bits (`long`) y números de punto flotante (`double`).
- **Documentos embebidos (Embedded Documents):** Permite crear **claves compuestas** utilizando un objeto BSON (ej. `{ sucursal: "CDMX", local: 5 }`).
- **Fechas y marcas de tiempo (Date / Timestamp):** Valores cronológicos.
- **Booleanos:** Valores `true` o `false` (soportados, aunque raramente utilizados en la práctica).

##### ⚠️ Reglas Clave de `_id`

1.  **Obligatoriedad:** Cada documento en una colección requiere un campo `_id`. Si se omite al insertar un registro, el controlador (driver) o el servidor de MongoDB generará un `ObjectId` automáticamente.
2.  **Unicidad:** El valor de `_id` debe ser único dentro de la misma colección. MongoDB gestiona esto de forma nativa creando un índice único automático para este campo.
3.  **Inmutabilidad:** Una vez que el documento es guardado en la base de datos, el valor de su `_id` **no se puede modificar**.

---

## Colecciones

- La colección es un conjunto de documentos.
  - Podemos tener datos polimórficos, cada uno con su estructura propia, es decir, no todos los documentos necesitan tener los mismos campos.
  - ![alt text](image-1.png)

Si los datos están juntos, intentaremos que todo esté en una sola base de datos. Es importante simplificar la estructura teniendo todos los datos relacionados en un solo documento para evitar la necesidad de realizar múltiples consultas y uniones complejas.

![alt text](image-3.png)

Cuando iniciamos con nuestra aplicación podemos insertar los datos directamente en la colección correspondiente, pero si llegamos a tener un gran volumen de datos o miles de consultas por segundo, podemos hacer uso de patrones de diseño para solucionar problemas de rendimiento, pasando de insertar la estructura que genera mi código a una estructura más optimizada y eficiente. Los cambios de esquema y las relaciones entre colecciones serán al final del proceso de optimización.

---

## Databases

### ¿Cómo almacenar datos en MongoDB?

En MongoDB, los datos se almacenan en **documentos BSON** dentro de **colecciones**, que a su vez pertenecen a una **base de datos**.

Si los datos están relacionados, es recomendable mantenerlos juntos en un solo documento para mejorar el rendimiento y simplificar las consultas. Todo esto ayuda a reducir la complejidad y el tiempo de respuesta de las operaciones en la base de datos. Si es que la logica de negocio requiere acceder a los datos de manera conjunta, mantenerlos en un solo documento es la mejor práctica.

![alt text](image-4.png)

En mongoDB la única manera de resolver las relaciones es mediante **referencias** entre documentos o **documentos embebidos**.

La elección entre referencias y documentos embebidos depende de la naturaleza de los datos y de los patrones de acceso de la aplicación. En general, los documentos embebidos son preferibles cuando los datos se acceden juntos con frecuencia, mientras que las referencias son útiles cuando los datos se actualizan de manera independiente o se comparten entre múltiples documentos. Por ejemplo, si tenemos un documento de un usuario y sus direcciones, es mejor **embeber** las direcciones dentro del documento del usuario si siempre accedemos a ellas juntas.

![alt text](image-6.png)

Por otro lado, si tenemos un documento de una pelicula y sus actores, es mejor usar **referencias** para los actores si estos se actualizan con frecuencia o se comparten entre múltiples películas. Esto permite mantener la información de los actores de manera independiente y evita la duplicación de datos, además de controlar el tamaño del documento de la película.

![Ejemplo de referencia entre documentos](image-7.png)

También contamos con el **patrón de referencia extendida**, que combina referencias y documentos embebidos para optimizar el acceso a los datos según las necesidades de la aplicación. Siguiendo el ejemplo anterior, podríamos tener un documento de un producto con un subconjunto de reseñas embebidas para acceso rápido, mientras que el resto de las reseñas se mantienen como referencias, o la referencia del usuario que realizó la reseña.

```json
// Colección: reviews (Con Referencia Extendida)

{
  "_id": "rev_991",
  "movie_id": "movie_inception_2010",
  "rating": 10,
  "comment": "Una obra maestra de la ciencia ficción, la música es increíble.",
  "date": "2026-03-15",
  "user": {
    "user_id": "usr_alice",
    "username": "AliceSciFi99",
    "avatar_url": "/images/avatars/alice.png"
  }
}
```

> En lugar de guardar solo "user_id": "usr_alice", extendemos la referencia incluyendo username y avatar_url. Si Alice cambia su contraseña o su correo, este documento no se altera; si cambia su foto de perfil, se evalúa si vale la pena o no actualizarlo aquí en segundo plano.
> 🔄

Existe otro patrón llamado **Patrón de Subconjunto (Subset Pattern)**, que consiste en mantener un subconjunto de datos relacionados embebidos dentro de un documento principal, mientras que el resto de los datos se almacenan en documentos separados y se referencian con el `_id`. Este patrón es útil cuando solo se necesita acceder a una parte de los datos con frecuencia, optimizando así el rendimiento y el uso del espacio de almacenamiento.

```json
// Colección: movies (Documento Principal - Ligero)
// Solo se incluyen las reseñas principales embebidas dentro del documento de la película.
{
  "_id": "movie_inception_2010",
  "title": "Inception",
  "director": "Christopher Nolan",
  "release_year": 2010,
  "genres": ["Sci-Fi", "Action"],
  "top_reviews": [
    {
      "review_id": "rev_991",
      "user_id": "usr_alice",
      "rating": 10,
      "comment": "Una obra maestra de la ciencia ficción, la música es increíble."
    },
    {
      "review_id": "rev_990",
      "user_id": "usr_bob",
      "rating": 9,
      "comment": "Visualmente impresionante, aunque un poco confusa al principio."
    }
  ]
}
```

```json
// Colección: reviews (Colección Secundaria - Historial Completo)
// Historial completo de reseñas de la película "Inception"
[
  {
    "_id": "rev_001",
    "movie_id": "movie_inception_2010",
    "user_id": "usr_zach",
    "rating": 8,
    "comment": "Buen ritmo, la vi en el cine en 2010 y me encantó.",
    "date": "2010-07-20"
  },
  ...
  {
    "_id": "rev_098",
    "movie_id": "movie_inception_2010",
    "user_id": "usr_emma",
    "rating": 9,
    "comment": "Excelente película, con una trama muy intrigante.",
    "date": "2010-07-21"
  }
]
```

En este ejemplo, se muestra cómo se aplica el Patrón de Subconjunto y el Patrón de Referencia Extendida en la práctica.

![alt text](image-8.png)

---

## Escalabilidad y alta disponibilidad

Para conseguir alta disponibilidad en MongoDB, es fundamental implementar múltiples máquinas que puedan replicar los datos entre sí, asegurando que si una falla, las demás puedan continuar sirviendo las solicitudes sin interrupción. Esto se logra mediante la configuración de un **replica set**, que es un grupo de instancias de MongoDB que mantienen el mismo conjunto de datos y proporcionan redundancia y alta disponibilidad.

El **replica set** es un grupo de instancias de MongoDB (sean servidores físicos, en la nube o containers de Docker) llamados nodos, donde cada nodo mantiene una copia de los datos y puede asumir el rol de primario o secundario según sea necesario.

MongoDB por defecto graba y lee del primario del replica set, asegurando consistencia en las operaciones de escritura y lectura.

![alt text](image-9.png)

### Replicación

La replicación en MongoDB se logra mediante la configuración de un **replica set**. Cada **replica set** tiene un nodo primario que recibe todas las operaciones de escritura y nodos secundarios que replican los datos del primario. En caso de que el nodo primario falle, uno de los nodos secundarios se promueve automáticamente a primario, asegurando la alta disponibilidad y la continuidad del servicio.

![alt text](image-10.png)

Es la solución de MongoDB para `garantizar la alta disponibilidad` de los datos mediante la `replicación entre múltiples nodos`.

![alt text](image-11.png)

### Sharding

El **sharding** en MongoDB es una técnica de particionamiento horizontal que permite distribuir los datos de una colección a través de múltiples servidores o shards. Cada shard contiene un subconjunto de los datos y el **mongos** actúa como un enrutador que dirige las consultas al shard correspondiente. Esto permite escalar la base de datos de manera eficiente y manejar grandes volúmenes de datos y altas tasas de consultas.

Es la solución de MongoDB para escalar horizontalmente y `manejar grandes volúmenes de datos` distribuidos entre `múltiples servidores`. Se pueden tener n shards según sea necesario para distribuir la carga y el almacenamiento de manera eficiente.

![alt text](image-12.png)

### Global data distribution with multi-cloud clusters

MongoDB permite la distribución global de datos mediante la configuración de clústeres multi-nube. Esto significa que los datos pueden estar replicados y particionados a través de diferentes regiones y proveedores de nube, asegurando baja latencia para los usuarios en distintas ubicaciones geográficas y alta disponibilidad en caso de fallos regionales.

![alt text](image-13.png)

## MongoDB & IA

MongoDB ofrece capacidades avanzadas para integrar inteligencia artificial (IA) y aprendizaje automático (ML) directamente con los datos almacenados sin necesidad de instalar herramientas adicionales. Nos permite hacer 2 cosas principales:

- Busqueda de texto avanzado en los datos almacenados.
- Busqueda de vectores.

En cada cluster existe una librería llamda Apache Lucene que permite realizar búsquedas avanzadas de texto y vectores directamente sobre los datos almacenados en MongoDB. Todos los proveedores de busqueda utilizan esta librería para ofrecer capacidades de búsqueda avanzadas.

![alt text](image-14.png)
