# SQL

Consulta primero el motor, la versión, las convenciones de nombres y el procedimiento de migración del proyecto. Las reglas de otra base de datos no se aplican automáticamente.

- Usa consultas parametrizadas. Nunca construyas SQL con entrada concatenada, incluidos identificadores; valida estos contra una lista permitida.
- Nombra tablas, columnas y restricciones de forma consistente con el dominio. Comprueba que cada restricción tiene un nombre entendible.
- Haz explícito el contrato de nulabilidad, claves, unicidad y referencias. No confíes solo en validaciones de aplicación.
- Escribe consultas legibles con alias claros y `JOIN` explícitos. Evita `SELECT *` en código que depende de columnas concretas.
- Revisa planes e índices para consultas críticas. Un índice añade coste de escritura; justifica su uso con evidencia.
- Controla transacciones, aislamiento y bloqueo. No mantengas transacciones abiertas durante llamadas externas.
- Escribe migraciones repetibles o versionadas, con orden de despliegue y recuperación. Separa ampliar, rellenar y retirar.
- Prueba con datos representativos y comprueba integridad, concurrencia y rendimiento cuando el riesgo exista.

Fuentes según el motor: [PostgreSQL documentation](https://www.postgresql.org/docs/), [MySQL reference manual](https://dev.mysql.com/doc/) y [SQLite documentation](https://www.sqlite.org/docs.html).
