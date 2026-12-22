# Vector Search

## What is vector search?

La diferencia de la búsqueda vectorial con la búsqueda tradicional es que en lugar de buscar coincidencias exactas, se busca la similitud entre vectores que representan conceptos.

![alt text](image.png)

Los vectores son la ubicación de un concepto en un espacio vectorial

Los vectores no solo tienen 2 dimensiones, pueden tener muchas más, dependiendo de la complejidad del concepto que representan.

![alt text](image-1.png)

Incluso pueden tener miles de dimensiones

## What are embeddings?

Son vectores de numeros que tienen la caracterstica de represntar semanticamente conceptos.
Cada dimensión del vector captura una característica semántica del concepto.

![alt text](image-2.png)

Entre más similar sea su significado (mas caracteristicas semantias tengan los conceptos), más cercanos estarán sus vectores en el espacio vectorial.

El embedding model es un modelo de machine learning que convierte conceptos en vectores en un espacio vectorial.

![alt text](image-3.png)

Diferentes modelos de embedding pueden capturar diferentes características semánticas de los conceptos.

![alt text](image-4.png)

## Vector search in MongoDB

![alt text](image-5.png)

En MongoDB, la búsqueda vectorial se realiza utilizando índices vectoriales que permiten encontrar vectores similares de manera eficiente. Esto es útil para aplicaciones como búsqueda semántica, recomendación de productos y detección de anomalías.

![alt text](image-6.png)

![alt text](image-7.png)

En la busqueda euclidiana, se calcula la distancia entre vectores utilizando la fórmula de la distancia euclidiana. Entre más pequeña sea la distancia, más similares son los vectores.

![alt text](image-8.png)

La similitud por coseno es una medida que indica qué tan similares son dos vectores en términos de su orientación en el espacio vectorial. Este se utiliza por defecto y con mas uso en el mercado. Además de que la busqueda por coseno es mas rapida que la busqueda por distancia euclidiana.
Los algoritmos de Voyage usan la busqueda por similitud de coseno para encontrar vectores similares de manera eficiente.

### Como usar vector search in MongoDB?

![alt text](image-9.png)

Para usar la búsqueda vectorial en MongoDB, primero se debe crear un índice vectorial en la colección correspondiente. Luego, se puede realizar una consulta de búsqueda vectorial utilizando el operador `$vectorSearch` y proporcionando el vector de consulta. MongoDB devolverá los documentos con vectores más similares al vector de consulta.

![alt text](image-10.png)

![alt text](image-11.png)

![alt text](image-12.png)

## Tuning vector search

### pre-filtering

El pre-filtrado es una técnica que permite reducir el conjunto de candidatos antes de realizar la búsqueda vectorial. Esto se puede hacer aplicando filtros basados en atributos de los documentos, como categorías, rangos de fechas o cualquier otro criterio relevante. Al reducir el número de vectores a comparar, se mejora la eficiencia de la búsqueda vectorial.

![alt text](image-13.png)

![alt text](image-14.png)

![alt text](image-15.png)

## Vector Quantization

Es un proceso para limitar/disminuir la cantidad de información que se utiliza para representar vectores en un espacio vectorial. Esto se logra mediante la cuantización de vectores, donde los vectores originales se aproximan a un conjunto más pequeño de vectores representativos. La cuantización vectorial permite reducir el almacenamiento y mejorar la eficiencia de la búsqueda vectorial, aunque puede introducir cierta pérdida de precisión.

![alt text](image-16.png)

- Scalar
 
![alt text](image-17.png)

- Binary


## Hybrid Search

La búsqueda híbrida combina la búsqueda vectorial con la búsqueda basada en filtros tradicionales. Esto permite realizar consultas más precisas al considerar tanto la similitud de vectores como los atributos específicos de los documentos. La búsqueda híbrida es útil en escenarios donde se requiere un equilibrio entre relevancia semántica y restricciones de negocio.

![alt text](image-18.png)

![alt text](image-19.png)