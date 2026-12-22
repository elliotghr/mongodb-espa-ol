Atlas search cera un indice y se diseña como queramos que funcine dependiendod e als capacidades que les quedams dar al usuario usando una sintaxis special

Es muy similar a un indice de un diccinario (indice invertido)

![alt text](image.png)

El motor de esto es apache Lucene. Esta integrado en mongoDB

![alt text](image-1.png)

> > Ejemplo de un índice en Atlas Search, mapeo estatico sobe el campo dish tipo string

![alt text](image-2.png)

Ejecución de query usando el indice

![alt text](image-3.png)

Los resultados se entrgan de acuerdo a la relevancia calculada por el motor de búsqueda de Atlas Search, de mayor a menor relevancia.

![alt text](image-4.png)

> Nota: La relevancia se calcula en base a la coincidencia de los términos de búsqueda con los campos indexados y otros factores definidos en la configuración del índice.

Esta clasificación usa un algoritmo para analizar la relacion entre los terminos del query y la manera en que se configuro/personalizó el indice, asignando una puntuación de relevancia a cada resultado.

![alt text](image-5.png)

Caracteristica #1

![alt text](image-6.png)

Caracteristica #2

![alt text](image-7.png)

Ejemplo de uso pára el feature 1

![alt text](image-8.png)

Ejemplo de uso pára el feature 2

![alt text](image-9.png)

Caracteristica 3

Que tan flexible es el índice para adaptarse a las coincidencias

![alt text](image-10.png)

Las features 1 y 2 usarán exact y similar matches

Caracteristica 4
Determinar si necesitamos normalización soporte de ulti lenguaje yy determinar como se comparta el analizador para romper los tokens correctamente.

Caracterstica 5

Caracterstica 5

![alt text](image-11.png)

Además ed saber si se necesita ser estatico o dinamico, ya que esto afecta en el performance y la manera en que se actualizan los datos en el índice. Es recomendable tener un balance entre complejidad y eficiencia.

## Ejemplo de configuración de indice par ala feature 1

![alt text](image-12.png)

![alt text](image-13.png)
![alt text](image-16.png)

![alt text](image-14.png)

Tipos de datos soportados por Atlas search Data Types

![alt text](image-15.png)

No todos funcionan con el dinamico

### Ejemplo de campo de tipo documento

![alt text](image-17.png)

También es valido si se tiene un campo con un array de documentos.

# Creación de pipelines para Atlas Search

Resumen de los indices:

![alt text](image-18.png)

Feature 1:

![alt text](image-20.png)

Text operator text.query es lo que capura el usuario en la búsqueda.
Al especificar fuzzy, el motor de búsqueda permitirá coincidencias aproximadas, lo que significa que se podrán encontrar resultados que sean similares al término de búsqueda ingresado, incluso si no coinciden exactamente. Esto es útil para manejar errores tipográficos o variaciones en la escritura.

Resultado de la busqueda con fuzzy:

![alt text](image-21.png)

Fuzzy es configurable para calibrar la forma en la que la busqueda se comporta.
Por ejemplo, se puede ajustar la tolerancia a errores tipográficos mediante parámetros como `maxEdits` y `prefixLength`, lo que permite controlar cuán estricta o flexible debe ser la coincidencia aproximada.

Uso de compound operator

El compound operator permite combinar múltiples condiciones de búsqueda, como `must`, `should` y `mustNot`, para crear consultas más complejas y precisas. Esto es útil cuando se desea aplicar varias reglas de coincidencia al mismo tiempo.

![alt text](image-22.png)

![alt text](image-23.png)

Etapas extra del pipeline, limit y project para el filtrado:

![alt text](image-24.png)

## Facets

Los facets permiten agrupar y contar documentos según ciertos criterios, lo que es útil para crear filtros y resúmenes en los resultados de búsqueda.

![alt text](image-25.png)

Ejemplo de operador:

![alt text](image-26.png)

Ejemplo de uso de facets:

![alt text](image-27.png)

![alt text](image-28.png)

Resultado de la agregación de facets:

![alt text](image-29.png)

Propiedad para limitar el número de resultados en cada facet:

![alt text](image-30.png)

