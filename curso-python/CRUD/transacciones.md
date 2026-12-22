# MongoDB con Python: Transacciones multidocumento con PyMongo

Una transacción es un conjunto de operaciones de base de datos que se ejecutan como una sola unidad.

Todas las operaciones deben completarse correctamente o ninguna debe aplicarse. Esta propiedad se conoce como **atomicidad (Atomicity)**.

## 1. ¿Cuándo utilizar transacciones?

Las transacciones son útiles cuando necesitamos garantizar la consistencia entre múltiples documentos o colecciones.

**Ejemplos:**

- Transferencias bancarias entre cuentas.
- Actualización de inventario y registro de una compra.
- Creación de registros relacionados en diferentes colecciones.

## 2. Métodos principales

PyMongo proporciona los siguientes métodos para trabajar con transacciones:

| Método                 | Descripción                                |
| ---------------------- | ------------------------------------------ |
| `start_session()`      | Inicia una sesión de cliente               |
| `with_transaction()`   | Inicia, ejecuta y confirma una transacción |
| `start_transaction()`  | Inicia una transacción manualmente         |
| `commit_transaction()` | Confirma los cambios                       |
| `abort_transaction()`  | Cancela los cambios                        |
| `end_session()`        | Finaliza la sesión                         |

El método `with_transaction()` simplifica el proceso y gestiona automáticamente determinados errores y reintentos.

## 3. Flujo de una transacción

1. Establecer una conexión con MongoDB.
2. Definir una función callback con las operaciones.
3. Iniciar una sesión mediante `start_session()`.
4. Ejecutar la función mediante `with_transaction()`.
5. Confirmar los cambios (Commit) o cancelarlos (Rollback).
6. Finalizar la sesión.

## 4. Sintaxis básica

```python
def callback(session):
    collection = session.client["bank"]["accounts"]

    collection.update_one(
        {"account_id": "ACC001"},
        {"$inc": {"balance": 100}},
        session=session
    )

with client.start_session() as session:
    session.with_transaction(callback)
```

> **Importante:** Todas las operaciones que formen parte de la transacción deben recibir el argumento `session=session`.

## 5. Ejemplo: Transferencia bancaria

Supongamos que necesitamos transferir $100 entre dos cuentas bancarias.

Utilizaremos dos colecciones:

- `accounts`: información de las cuentas bancarias.
- `transfers`: historial de transferencias.

La transacción debe realizar tres operaciones:

1. Restar $100 de la cuenta del remitente.
2. Sumar $100 a la cuenta del destinatario.
3. Registrar la transferencia.

Si alguna operación falla, ninguna de las modificaciones debe guardarse.

### Definir la función callback

```python
def callback(
    session,
    transfer_id,
    sender_id,
    receiver_id,
    amount
):
    db = session.client["bank"]

    accounts = db["accounts"]
    transfers = db["transfers"]

    if amount <= 0 or sender_id == receiver_id:
        raise ValueError("Transferencia inválida")

    # Restar saldo al remitente
    sender = accounts.update_one(
        {
            "account_id": sender_id,
            "balance": {"$gte": amount}
        },
        {
            "$inc": {"balance": -amount},
            "$push": {
                "transfers_complete": transfer_id
            }
        },
        session=session
    )

    if sender.matched_count != 1:
        raise ValueError("Cuenta inexistente o saldo insuficiente")

    # Sumar saldo al destinatario
    receiver = accounts.update_one(
        {"account_id": receiver_id},
        {
            "$inc": {"balance": amount},
            "$push": {
                "transfers_complete": transfer_id
            }
        },
        session=session
    )

    if receiver.matched_count != 1:
        raise ValueError("Cuenta destinataria inexistente")

    # Registrar la transferencia
    transfers.insert_one(
        {
            "_id": transfer_id,
            "sender_id": sender_id,
            "receiver_id": receiver_id,
            "amount": amount
        },
        session=session
    )
```

### Ejecutar la transacción

Utilizamos una función `lambda` para pasar parámetros adicionales al callback.

```python
with client.start_session() as session:
    session.with_transaction(
        lambda s: callback(
            s,
            transfer_id="TR001",
            sender_id="ACC001",
            receiver_id="ACC002",
            amount=100
        )
    )

print("Transaction successful")

client.close()
```

La función callback puede reutilizarse para realizar diferentes transferencias.

**Nota:** Se agregaron validaciones de saldo, existencia de cuentas y monto positivo al ejemplo original para evitar confirmar transferencias incompletas o inválidas.

## 6. Operadores utilizados

| Operador | Descripción                                   |
| -------- | --------------------------------------------- |
| `$inc`   | Incrementa o disminuye un valor numérico      |
| `$push`  | Agrega un elemento a un arreglo               |
| `$gte`   | Comprueba si un valor es mayor o igual a otro |

## 7. Commit y Rollback

### Commit (transacción exitosa)

| Operación                   | Resultado  |
| --------------------------- | ---------- |
| Restar saldo al remitente   | Confirmado |
| Sumar saldo al destinatario | Confirmado |
| Registrar transferencia     | Confirmado |

Todos los cambios se guardan.

### Rollback (transacción fallida)

| Operación                   | Resultado                |
| --------------------------- | ------------------------ |
| Restar saldo al remitente   | Revertido                |
| Sumar saldo al destinatario | Revertido o no ejecutado |
| Registrar transferencia     | No guardado              |

Ningún cambio de la transacción se conserva.

## 8. Consideraciones importantes

- Las transacciones requieren un Replica Set o un Sharded Cluster; no funcionan en servidores standalone.
- Por defecto, el tiempo de vida máximo de una transacción en el servidor es de 60 segundos.
- `with_transaction()` puede ejecutar el callback más de una vez ante determinados errores transitorios.
- Evitar enviar correos, realizar peticiones HTTP u otros efectos externos dentro del callback.
- Una actualización sin coincidencias no genera automáticamente un error. Es necesario validar `matched_count`.
- La sesión se cierra automáticamente al salir del bloque `with`.
- Las operaciones sobre un único documento ya son atómicas en MongoDB.
- Para sistemas financieros reales, utilizar `Decimal128` o cantidades enteras en centavos en lugar de `float`.

## 9. Resumen rápido

| Concepto             | Descripción                                        |
| -------------------- | -------------------------------------------------- |
| Transaction          | Conjunto de operaciones ejecutadas como una unidad |
| Atomicity            | Todas las operaciones se aplican o ninguna         |
| Session              | Contexto asociado a las operaciones                |
| Callback             | Función que contiene las operaciones               |
| Commit               | Confirmación de los cambios                        |
| Rollback             | Cancelación de los cambios                         |
| `with_transaction()` | Gestiona automáticamente la transacción            |

## Para recordar

- **Iniciar sesión:** `client.start_session()`.
- **Ejecutar transacción:** `session.with_transaction(callback)`.
- **Vincular operaciones:** `session=session`.
- **Pasar parámetros adicionales:** utilizar una función `lambda`.
- **Confirmar cambios:** Commit.
- **Cancelar cambios:** Rollback.
- **Buena práctica:** mantener las transacciones cortas y validar el resultado de cada operación.

**Concepto clave:** Las transacciones multidocumento garantizan la atomicidad de operaciones relacionadas, incluso cuando afectan diferentes documentos y colecciones. Todas las operaciones se confirman juntas o ninguna se aplica.
