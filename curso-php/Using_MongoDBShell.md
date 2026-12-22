# MongoDB Shell: Operaciones básicas con mongosh

## 1. Insertar y consultar documentos

MongoDB Shell (`mongosh`) permite interactuar con las bases de datos mediante comandos.

**Insertar un documento:**

Se utiliza `insertOne()` para agregar un documento a una colección.

```javascript
db.movies.insertOne({
  title: "Christmas Vacation",
  year: 1989,
});
```

**Consultar documentos:**

Se utiliza `find()` para buscar documentos.

```javascript
db.movies.find({ title: "Christmas Vacation" });
```

> **Importante:** MongoDB permite insertar documentos con diferentes campos dentro de una misma colección. Cada documento recibe un identificador único (`_id`).

## 2. Ejecutar funciones JavaScript

`mongosh` está basado en Node.js, por lo que permite ejecutar código JavaScript.

**Ejemplo:** función para calcular el cubo de un número.

```javascript
function cube(num) {
  return num ** 3;
}

cube(16); // 4096
```

Las funciones pueden utilizarse durante la sesión actual de MongoDB Shell.

## 3. Cambiar de base de datos

Se utiliza `db.getSiblingDB()` para acceder a otra base de datos desde un script.

```javascript
db = db.getSiblingDB("sample_training");
```

**Ventaja:** permite trabajar con diferentes bases de datos sin configurar nuevamente la conexión.

## 4. Ejecutar scripts externos

El método `load()` permite cargar y ejecutar archivos JavaScript dentro de `mongosh`.

**Ejemplo:**

```javascript
load("randomPost.js");
```

El archivo puede contener consultas, funciones y operaciones sobre MongoDB.

**Ejemplo de script:**

```javascript
db = db.getSiblingDB("sample_training");

const result = db.posts.aggregate([{ $sample: { size: 1 } }]).toArray();

print(result[0].body);
```

- **aggregate():** procesa y analiza documentos.
- **$sample:** selecciona documentos aleatorios.
- **print():** muestra información en consola.

## 5. Editar funciones desde mongosh

MongoDB Shell permite utilizar un editor de texto externo, como Vim.

**Consultar el editor configurado:**

```javascript
config.get("editor");
```

**Configurar un editor:**

```javascript
config.set("editor", "vim");
```

**Editar una función:**

```javascript
edit cube
```

Esto abre la función en el editor configurado para modificarla.

> **Ventaja:** facilita la edición de funciones y comandos largos.

## 6. Resumen rápido

| Comando             | Función                          |
| ------------------- | -------------------------------- |
| `insertOne()`       | Inserta un documento             |
| `find()`            | Consulta documentos              |
| `db.getSiblingDB()` | Cambia de base de datos          |
| `load()`            | Ejecuta un archivo JavaScript    |
| `aggregate()`       | Procesa y analiza documentos     |
| `$sample`           | Selecciona documentos aleatorios |
| `print()`           | Muestra información en consola   |
| `config.get()`      | Consulta una configuración       |
| `config.set()`      | Modifica una configuración       |
| `edit`              | Edita funciones o comandos       |

## Para recordar

**Las principales operaciones de mongosh son:**

1. **Insertar:** `insertOne()`
2. **Consultar:** `find()`
3. **Cambiar de base de datos:** `db.getSiblingDB()`
4. **Ejecutar scripts:** `load()`
5. **Editar funciones:** `edit`

**Concepto clave:** MongoDB Shell permite ejecutar comandos de MongoDB y código JavaScript para consultar, modificar y procesar datos.
