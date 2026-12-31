# Compatibilidad y evolución de contratos

Un contrato compartido puede ser una API, un evento, un esquema persistido, una interfaz pública, una CLI o una configuración. Refactorizar preserva comportamiento; evolucionar un contrato cambia lo que otros consumidores pueden esperar. Identifica primero cuál de los dos ocurre.

## Inventario de consumidores

- Localiza consumidores directos e indirectos: código, clientes externos, trabajos diferidos, eventos en cola, datos persistidos y documentación pública.
- Comprueba qué versión está desplegada o soportada. Los consumidores de un repositorio no representan a todos los externos.
- Distingue contrato publicado de detalle interno. No conviertas un detalle de implementación en promesa sin necesidad.
- Si no puedes enumerar consumidores, conserva una ruta compatible y declara qué falta verificar.

## Versionado

- Prefiere cambios aditivos y compatibles: campos opcionales, valores por defecto seguros, nuevas operaciones o rutas paralelas.
- Evita romper significado, tipo, nulabilidad, formato, límites o efectos de un campo existente aunque su nombre no cambie.
- Usa versión explícita solo cuando haga falta convivencia real de contratos. No crees `v2` por precaución ni mantengas versiones sin consumidores.
- Trata el versionado de eventos y esquemas como parte del contrato. Un evento inmutable no se reinterpreta en sitio.

## Deprecación

- Anuncia el cambio con plazo, motivo y ruta de migración. Mantén disponible la ruta anterior durante el periodo acordado.
- Identifica uso real antes de retirar. Un consumidor desconocido cuenta como uso no descartado.
- Retira en pasos verificables: marcar, instrumentar, migrar, conservar periodo de gracia y eliminar.
- Documenta la versión retirada y la fecha. No borres compatibilidad de forma silenciosa.

## Migración de esquemas y datos

- Separa migración de esquema, relleno de datos y cambio de lectura. Amplía, migra y luego retira.
- Haz la migración repetible o registra su avance. Comprueba integridad antes y después.
- Conserva lectura de datos antiguos mientras exista escritura antigua o inevitable.
- Define plan de vuelta compatible con los datos escritos durante el cambio. Revertir código no revierte datos.
- Consulta [operación](operations.md) para copias, despliegue y recuperación.

## Pruebas de contrato

- Prueba el contrato observable, no la implementación interna: forma, códigos de error, efectos y compatibilidad.
- Añade al menos un caso de consumidor antiguo frente al nuevo productor o viceversa cuando el riesgo lo justifique.
- Verifica valores por defecto y campos ausentes. Un campo opcional nuevo no debe romper lectores antiguos.
- Si existe una herramienta de esquema o contrato compatible con el proyecto, úsala. No añadas infraestructura nueva sin necesidad.
