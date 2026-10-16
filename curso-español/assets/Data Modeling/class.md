# Data Modeling

1. Equivalencia de Modelos: SQL vs. MongoDB#

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image.png)

Si bien existen equivalencias entre los modelos de datos en SQL y MongoDB, es importante entender que MongoDB utiliza un enfoque basado en documentos, a comparación de las row (filas) tradicionales en SQL, lo que permite una mayor flexibilidad y escalabilidad en comparación con las bases de datos relacionales tradicionales, principalmente en la forma en que se estructuran y almacenan los datos, permitiendo embeber documentos dentro de otros documentos y evitando la necesidad de uniones complejas.

## Conceptos de diseño del modelo de datos en MongoDB

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image-1.png)

- `Embedding:` Consiste en incluir documentos dentro de otros documentos, lo que permite almacenar datos relacionados juntos y reducir la necesidad de uniones.
- `Arrays:` Permite almacenar múltiples valores dentro de un solo campo, facilitando la representación de relaciones uno a muchos dentro de un documento.
- `Polymorphic Schemas:` Permite que los documentos dentro de la misma colección tengan diferentes estructuras, lo que proporciona flexibilidad para manejar datos heterogéneos.

## Esquema de validación opcional en MongoDB

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image-2.png)

MongoDB permite definir esquemas de validación opcionales para las colecciones, lo que ayuda a garantizar que los documentos cumplan con ciertas reglas y estructuras sin imponer un esquema rígido. Esto proporciona un equilibrio entre flexibilidad y consistencia en el modelado de datos.

## Referencia como medio para normalizar

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image-3.png)

## Metodología de Modelado de Datos en MongoDB

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image-4.png)

Esta metodología define un flujo secuencial en 4 etapas para diseñar esquemas eficientes en bases de datos NoSQL:

1.  Entidades (Entities)
    - Objetivo: Identificar las entidades del dominio y describir sus propiedades o atributos principales.
    - Enfoque: Definir los objetos de negocio conceptuales (usuarios, productos, pedidos, etc.).
2.  Cargas de Trabajo (Workloads)
    - Objetivo: Calificar y cuantificar las operaciones del sistema.
    - Enfoque: Analizar qué consultas se realizarán, con qué frecuencia (operaciones de lectura/escritura por segundo) y cuáles son las operaciones críticas para el rendimiento.
3.  Relaciones (Relationships)
    - Objetivo: Identificar y cuantificar las relaciones entre entidades para decidir el mecanismo de estructuración.
    - Decisión clave: Evaluar si es más conveniente incrustar (Embed) los datos dentro del mismo documento o referenciarlos (Reference) entre colecciones.
4.  Patrones de Diseño (Patterns)
    - Objetivo: Optimizar el esquema final e identificar buenas prácticas.
    - Enfoque: Aplicar patrones avanzados de diseño de MongoDB (como Bucketing, Outlier, Extended Reference) y evitar antipatrones que impacten en el rendimiento.

Resumen rápido (para memorizar)  
Entidades (lo que existe) $\rightarrow$ Cargas de Trabajo (cómo se usa) $\rightarrow$ Relaciones (Embed vs. Reference) $\rightarrow$ Patrones (optimización final).

### Flujo de Entidades

#### Entidades

Las entidades representan los objetos en una base de datos que son unicas e independientes entre sí.

#### Atributos

Propiedades individuales que describen las características de una entidad.

1.- Requerimientos funcionales

Se refieren a las funcionalidades que el sistema debe cumplir desde la perspectiva del usuario.  
![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image-5.png)

2.- Definir las entidades con sus atributos

Solo pensar en los atributos, no es necesario pensar en tipos de datos por el momento, ni relaciones, ni nada, por el momento solo se identifican los atributos de cada entidad.

| Book entities | Author and Publisher entities |
| ------------- | ----------------------------- |
|               |                               |

3.- Identificar campos comunes y polimórficos entre las entidades.

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image-7.png)

4.- Resultado final de las entidades

![alt text](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/Users/elliot.gandarilla/Documents/MongoDB/curso-espa%C3%B1ol/assets/Data%20Modeling/image-9.png)

> Los datos a los que se accede conjuntamente deben almacenarse juntos  
>  $\downarrow$ $\newline$
> Esto genera un mejor performance y eficiencia en la aplicación

### Flujo de Carga de Trabajo (Workload)

El objetivo de este paso es estimar y calificar las operaciones que la aplicación realizará sobre la base de datos para definir un modelo de datos optimizado para el caso de uso real.

1. Componentes de la Matriz de Carga de Trabajo

   Para analizar cada caso de uso, se documenta una tabla con las siguientes columnas:
   - Entidades (Entities): Los objetos o dominios involucrados en la consulta (ej. Books, Authors, Reviews, Users).
   - Operación (Operation): La acción específica del sistema (ej. consultar detalles de un libro, agregar una reseña, vender una copia).
   - Información requerida (Information Needed): Los atributos exactos que deben proyectarse o retornarse (ej. Book details + rating).
   - Tipo (Type): Indica si la operación es de Lectura (Read) o Escritura (Write).
   - Tasa / Frecuencia (Rate): El volumen o frecuencia estimada con la que se ejecuta la operación (ej. 1000/sec, 5/sec, 2/day).

   ![alt text](image-10.png)

   Esto se logra analizando las transacciones por segundo (TPS) para determinar si se lee o se escribe más en la base de datos. Lo ideal es obtener esta información del cliente o del equipo que gestiona la aplicación, en caso de que ellos no conozcan las TPS que se manejan se realizá una estimación basada en la investigación y experiencia previa.

   Se deben considerar también los picos de carga y la distribución de las operaciones a lo largo del tiempo para tener un panorama completo del comportamiento de la aplicación, saber el crecimiento esperado y planificar la capacidad de la base de datos en consecuencia.

2. Puntos Clave de Análisis
   1. Relación Lectura vs. Escritura (Read/Write Ratio): Identificar si la base de datos tendrá un sesgo hacia lecturas (lectura intensiva) o escrituras. Esto influye directamente en las decisiones de incrustación (embedding) vs. referencia e indexación.
   2. Estimación de TPS (Transacciones por Segundo): Lo ideal es obtener estos datos directamente del equipo del producto o cliente. Si no se conocen, se estiman mediante investigación, métricas de sistemas similares o proyecciones de negocio.
   3. Picos de Carga y Crecimiento: No solo hay que medir el promedio, sino considerar los picos de tráfico (eventos, temporadas altas) y la distribución del tráfico en el tiempo para planificar la capacidad y la escalabilidad.

Resumen Rápido (para memorizar)
Medir el tipo (Read/Write), la frecuencia (Rate) y el volumen de cada operación permite diseñar esquemas que prioricen el rendimiento donde más importa.

### Relaciones

En las bases de datos relaciones existen las relaciones:

- Uno a Uno (1:1)
- Uno a Muchos (1:N)
- Muchos a Muchos (N:N)

Sin embargo, en las bases de datos NoSQL como MongoDB, nosotros tenemos dos enfoques principales para manejar las relaciones:

- Incrustación (Embedding): Los documentos relacionados se almacenan dentro del mismo documento.
- Referencia (Referencing): Los documentos relacionados se almacenan por separado y se enlazan mediante referencias.

Pero cada enfoque tiene dos maneras de implementarse:

![alt text](image-11.png)

#### Embeeding on the "one" side

En este enfoque, el documento del lado "uno" contiene un campo que incrusta los documentos relacionados del lado "muchos". Esto es útil cuando los datos del lado "muchos" se acceden con frecuencia junto con el documento del lado "uno" y la cantidad de documentos relacionados es manejable.

![alt text](image-12.png)

#### Embeeding on the "many" side

En este enfoque, cada documento del lado "muchos" contiene un campo que incrusta el documento relacionado del lado "uno". Esto es útil cuando los datos del lado "uno" se acceden con frecuencia junto con los documentos del lado "muchos" y la cantidad de documentos del lado "muchos" es grande pero manejable.

![alt text](image-13.png)

#### Referencing on the "one" side

En este enfoque, el documento del lado "muchos" contiene un campo que referencia al documento relacionado del lado "uno". Esto es útil cuando los datos del lado "uno" se acceden con frecuencia junto con los documentos del lado "muchos", pero no se desea incrustar los datos directamente.

![alt text](image-14.png)

#### Referencing on the "many" side

En este enfoque, el documento del lado "uno" contiene un campo que referencia a los documentos relacionados del lado "muchos". Esto es útil cuando los datos del lado "muchos" se acceden con frecuencia junto con el documento del lado "uno", pero la cantidad de documentos del lado "muchos" es grande y no se desea incrustarlos directamente.

![alt text](image-15.png)

Aqui también se recomienda hacer una referencia extendida (Extended Referencing), donde se pueden almacenar referencias adicionales o metadatos sobre la relación entre los documentos, lo que permite consultas más complejas y optimización del rendimiento.

### Modelando relaciones One to One (1:1)

Embeber en una relación One to One (1:1) significa que un documento contiene un campo que incrusta el documento relacionado.

![alt text](image-16.png)

La excepción a esta regla es cuando los documentos relacionados son muy grandes o se acceden con poca frecuencia, en cuyo caso puede ser más eficiente usar referencias en lugar de incrustación.

![alt text](image-17.png)

### Modelando relaciones Many to Many (N:N)

En una relación Many to Many (N:N), podemos hacer uso de arreglos de referencias en el lado "muchos" o al que más se accede para almacenar referencias a los documentos relacionados del otro lado. Esto permite mantener la relación sin necesidad de incrustar todos los documentos relacionados, lo que puede ser ineficiente si la cantidad de documentos es grande.

![alt text](image-18.png)

Una mejor manera de hacerlo es haciendo uso de patron de referencia extendida

![alt text](image-19.png)

### Modelando relaciones One to Many (1:N)

En MongoDB tenemos 3 maneras para categorizar y modelar relaciones One to Many (1:N).

![alt text](image-20.png)

- One to Few (1:F)
  - Un número pequeño de documentos relacionados
  - Usualmente se embeberán junto con el documento del lado "uno"
  - El documento embebido no debe contener datos que se actualicen con frecuencia ni ser una entidad independiente
- One to Many (1:N)
  - Un número moderado de documentos relacionados
  - Definir si el acceso a la información se accede junto o separado
    - Si es junto, se puede considerar la incrustación (embedding)
    - Si es separado, se debe considerar el uso de referencias (referencing)
    - Si no se sabe, se puede optar por referencias para mayor flexibilidad
- One to Zillions (1:Z)
  - Un número muy grande de documentos relacionados
  - Referenciar en el lado "muchos" es la estrategia recomendada (similar a las relaciones de bases de datos relacionales)

## Resumen de un modelado de relaciones eficiente

![alt text](image-21.png)

## Validación de Schemas

- Opcional
- Puede ser aplicado por cada colección
- Se ejecuta en la capa de base de datos, asegurando que los documentos cumplan con las reglas definidas antes de ser almacenados.
- Trabaja con colecciones polimorficas y documentos embebidos

  1.- Reglas
  Las reglas de validación de schemas definen las condiciones que deben cumplir los documentos antes de ser almacenados en la base de datos. Estas reglas pueden incluir tipos de datos, valores permitidos, campos obligatorios, y estructuras de documentos embebidos.

![alt text](image-22.png)

2.- Niveles

- Strict: Aplica las reglas a todos los documentos insertados o actualizados.
- Moderate: Aplica las reglas a los documentos nuevos, pero permite que los documentos existentes que no cumplan con las reglas permanezcan en la colección.

3.- Acciones

- Error: Rechaza cualquier operación que viole las reglas de validación.
- Warn: Permite la operación, pero genera una advertencia sobre la violación de las reglas de validación.

Ejemplo de esquema de validación
![alt text](image-23.png)

Comando para aplicar el esquema de validación
![alt text](image-24.png)
