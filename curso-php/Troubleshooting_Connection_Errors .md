# MongoDB Atlas: Errores comunes de conexión

## 1. Error de acceso a la red (Network Access)

**Causa:** La dirección IP no tiene permiso para conectarse al clúster.

**Solución:**
1. Entrar a MongoDB Atlas.
2. Ir a **Network Access**.
3. Seleccionar **Add IP Address**.
4. Agregar nuestra IP y guardar los cambios.

> **Importante:** Evitar permitir conexiones desde cualquier IP (`0.0.0.0/0`) por seguridad.

## 2. Error de autenticación (Authentication Error)

**Causa:**
- Usuario o contraseña incorrectos.
- El usuario no existe en MongoDB Atlas.
- El usuario no tiene los permisos necesarios.

**Solución:**
1. Verificar usuario y contraseña.
2. Ir a **Database Access**.
3. Comprobar que el usuario exista.
4. Si no existe, crearlo y asignarle los permisos necesarios.

> **Importante:** Las contraseñas distinguen entre mayúsculas y minúsculas.

## 3. Demasiadas conexiones (Too Many Connections)

**Causa:** El clúster alcanzó el límite de conexiones simultáneas.

**Solución:**
- **Escalar el clúster:** aumentar su capacidad.
- **Reiniciar la aplicación:** liberar conexiones abiertas.
- **Configurar `maxPoolSize`:** limitar las conexiones del pool.

Ejemplo:

`mongodb+srv://usuario:password@cluster.mongodb.net/?maxPoolSize=50`

## 4. Resumen rápido

| Error | Causa | Solución |
|---|---|---|
| Network Access | IP no autorizada | Agregar IP en Atlas |
| Authentication | Credenciales incorrectas | Verificar usuario y contraseña |
| Too Many Connections | Exceso de conexiones | Escalar o usar `maxPoolSize` |

## 5. Conceptos clave

- **Network Access:** controla las IP autorizadas.
- **Database Access:** administra usuarios y permisos.
- **mongosh:** herramienta para conectarse a MongoDB.
- **Connection Pool:** conjunto de conexiones reutilizables.
- **maxPoolSize:** limita el número de conexiones del pool.

## Para recordar

**Si no conecta, revisar en este orden:**

1. **Red:** ¿Mi IP está autorizada?
2. **Usuario:** ¿Mis credenciales son correctas?
3. **Conexiones:** ¿El clúster alcanzó su límite?

**Buena práctica:** probar los cambios en desarrollo antes de aplicarlos en producción.