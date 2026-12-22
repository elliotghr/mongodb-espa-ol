# MongoDB con PHP: Instalación y configuración

## 1. Instalar la extensión de MongoDB

Para utilizar MongoDB con PHP, primero debemos instalar su extensión oficial mediante **PECL**, un administrador de extensiones de PHP.

**Instalar la extensión:**

```bash
pecl install mongodb
```

> **Nota:** En Windows, si no se puede utilizar PECL, es necesario descargar los archivos DLL correspondientes.

## 2. Configurar PHP (php.ini)

Después de instalar la extensión, debemos habilitarla en PHP.

**Localizar el archivo de configuración:**

```bash
php --ini
```

**Agregar al archivo `php.ini`:**

```ini
extension=mongodb.so
```

**Verificar que la extensión esté habilitada:**

```bash
php -m
```

Si aparece `mongodb` en la lista, la extensión está instalada correctamente.

## 3. Instalar la librería de MongoDB con Composer

**Composer** es el administrador de dependencias de PHP y permite instalar la librería oficial de MongoDB.

**Inicializar un proyecto:**

```bash
composer init
```

**Instalar la librería:**

```bash
composer require mongodb/mongodb
```

> **Nota:** El video utiliza `mongodb/mongodb:^1.15`, que permite instalar versiones compatibles de la serie 1.x. Para proyectos nuevos, conviene utilizar una versión compatible con PHP y la extensión instalados.

**Verificar la instalación:**

```bash
composer show mongodb/mongodb
```

## 4. Cargar la librería en PHP

Para utilizar las dependencias instaladas con Composer, debemos incluir el archivo `autoload.php`.

```php
<?php

require 'vendor/autoload.php';
```

Esto permite utilizar las clases de MongoDB dentro de nuestra aplicación.

## 5. Resumen rápido

| Comando | Función |
|---|---|
| `pecl install mongodb` | Instala la extensión de MongoDB |
| `php --ini` | Localiza el archivo php.ini |
| `extension=mongodb.so` | Habilita la extensión |
| `php -m` | Muestra las extensiones habilitadas |
| `composer init` | Inicializa un proyecto PHP |
| `composer require mongodb/mongodb` | Instala la librería de MongoDB |
| `composer show mongodb/mongodb` | Verifica la librería instalada |
| `require 'vendor/autoload.php'` | Carga las dependencias de Composer |

## Para recordar

**Pasos principales para utilizar MongoDB con PHP:**

1. **Instalar:** la extensión con PECL.
2. **Configurar:** habilitar MongoDB en `php.ini`.
3. **Verificar:** comprobar la extensión con `php -m`.
4. **Instalar:** la librería mediante Composer.
5. **Cargar:** las dependencias con `vendor/autoload.php`.

**Concepto clave:** La extensión de MongoDB permite la comunicación de PHP con MongoDB, mientras que la librería instalada con Composer proporciona clases y métodos para trabajar fácilmente con la base de datos.