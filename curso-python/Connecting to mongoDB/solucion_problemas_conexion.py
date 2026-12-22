# MongoDB con Python: Solución de problemas de conexión

Al utilizar PyMongo para conectarnos a MongoDB Atlas, podemos encontrar dos tipos comunes de errores:

- Errores de acceso a la red (Network Access).
- Errores de autenticación (Authentication).

## 1. Error de acceso a la red

**Mensaje de error:**

```text
pymongo.errors.ServerSelectionTimeoutError
```

Este error indica que PyMongo no pudo encontrar un servidor disponible dentro del tiempo de espera establecido.

### Posibles causas

- La dirección IP no está autorizada en MongoDB Atlas.
- Problemas de conexión a Internet.
- Restricciones del firewall.
- Problemas de resolución DNS.
- Clúster no disponible.

### Solución en MongoDB Atlas

1. Acceder al proyecto en MongoDB Atlas.
2. Ir a **Network Access**.
3. Seleccionar **Add IP Address**.
4. Seleccionar **Add Current IP Address**.
5. Confirmar los cambios.
6. Esperar a que los cambios se apliquen.
7. Ejecutar nuevamente la aplicación.

> **Advertencia:** La opción Allow Access From Anywhere (`0.0.0.0/0`) permite conexiones desde cualquier dirección IP. No se recomienda utilizarla en producción.

## 2. Error de autenticación

**Mensaje de error:**

```text
pymongo.errors.OperationFailure: Authentication failed
```

Este error indica que MongoDB no pudo autenticar al usuario.

### Posibles causas

- Nombre de usuario incorrecto.
- Contraseña incorrecta.
- Usuario inexistente.
- Contraseña no especificada en la URI.
- Caracteres especiales sin codificar en las credenciales.
- Base de datos de autenticación incorrecta (`authSource`).

### Solución

Verificar las credenciales en la sección **Database Access** de MongoDB Atlas y revisar la cadena de conexión.

**Archivo `.env`:**

```dotenv
MONGODB_URI="mongodb+srv://<username>:<password>@cluster0.example.mongodb.net/"
```

Reemplazar correctamente:

- `<username>`: usuario de la base de datos.
- `<password>`: contraseña del usuario.

> **Importante:** El usuario de la base de datos no es necesariamente el mismo usuario que utilizamos para iniciar sesión en MongoDB Atlas.

## 3. Contraseñas con caracteres especiales

Si las credenciales contienen caracteres especiales como `@`, `:`, `/` o `#`, deben codificarse para utilizarlas dentro de una URI.

Python permite realizar esta conversión mediante `quote_plus()`.

```python
from urllib.parse import quote_plus

password = quote_plus("Password@123")

print(password)
```

**Resultado:**

```text
Password%40123
```

## 4. Manejar errores de conexión con PyMongo

Podemos utilizar `try-except` para identificar los diferentes errores de conexión.

```python
import os

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import (
    ServerSelectionTimeoutError,
    OperationFailure,
    PyMongoError
)

load_dotenv()

client = MongoClient(
    os.environ["MONGODB_URI"],
    serverSelectionTimeoutMS=5000
)

try:
    client.admin.command("ping")

    print("Conexión exitosa")

except ServerSelectionTimeoutError:
    print("Error de conexión: verificar red e IP autorizada")

except OperationFailure as e:
    if e.code == 18:
        print("Error de autenticación: verificar credenciales")
    else:
        print("Error al ejecutar la operación")

except PyMongoError:
    print("Error de MongoDB")

finally:
    client.close()
```

La opción `serverSelectionTimeoutMS=5000` establece un tiempo de espera de 5 segundos para seleccionar un servidor disponible.

## 5. Resumen de errores comunes

| Error                          | Posible causa                            | Solución                              |
| ------------------------------ | ---------------------------------------- | ------------------------------------- |
| `ServerSelectionTimeoutError`  | IP no autorizada o servidor inaccesible  | Revisar Network Access y conectividad |
| `OperationFailure` (código 18) | Credenciales incorrectas                 | Verificar usuario y contraseña        |
| `OperationFailure` (código 13) | Permisos insuficientes                   | Revisar roles del usuario             |
| `ConfigurationError`           | Configuración incorrecta o problemas DNS | Revisar URI y DNS                     |
| `InvalidURI`                   | Cadena de conexión inválida              | Corregir el formato de la URI         |

## 6. Checklist de diagnóstico

- [x] Verificar que el clúster esté disponible.
- [ ] Verificar la conexión a Internet.
- [ ] Comprobar que la IP esté autorizada.
- [ ] Verificar el usuario de la base de datos.
- [ ] Verificar la contraseña.
- [ ] Revisar la cadena de conexión.
- [ ] Codificar caracteres especiales en las credenciales.
- [ ] Comprobar los permisos del usuario.
- [ ] Ejecutar `client.admin.command("ping")`.

## Para recordar

- **Network Access:** controla desde qué direcciones IP se permite la conexión.
- **Database Access:** administra usuarios, credenciales y permisos.
- **ServerSelectionTimeoutError:** indica problemas para localizar un servidor disponible.
- **Authentication failed:** indica problemas de autenticación.
- **Connection String:** debe contener credenciales y parámetros válidos.
- **Ping:** permite comprobar la conectividad.
- **Seguridad:** almacenar las credenciales en variables de entorno y evitar autorizar todas las direcciones IP.

**Concepto clave:** Para establecer una conexión exitosa con MongoDB Atlas, debemos contar con acceso a la red y credenciales de autenticación válidas. Ambos mecanismos de seguridad son independientes.

![alt text](image-2.png)

![alt text](image-3.png)
