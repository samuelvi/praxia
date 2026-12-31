# Selección de conocimiento

El modo manual elegido conserva la dirección de la tarea. Los módulos siguientes son archivos, no comandos. Lee solo la fila que afecta a una decisión. Combina filas si el trabajo cruza límites reales. El alcance y las reglas del entorno prevalecen sobre cualquier sugerencia externa.

| Si necesitas… | Abre primero | Resultado mínimo |
| --- | --- | --- |
| Elegir arquitectura | [Decisiones](architecture.md) | Alternativa mínima, coste y motivo |
| Descubrir reglas, contextos o agregados | [DDD](architecture/ddd.md) | Lenguaje, responsable, invariante y contraejemplo |
| Separar una API, CLI o proveedor | [Hexagonal](architecture/hexagonal.md) | Caso de uso, puerto, adaptador y composición |
| Separar consultas y escrituras, auditar o publicar eventos | [CQRS](architecture/cqrs.md) | Autoridad, transacción, consistencia y errores |
| Reconstruir estado desde eventos | [Event Sourcing](architecture/event-sourcing.md) | Decisión, concurrencia, reconstrucción y recuperación |
| Diseñar una vista o un sistema visual | [Dirección de diseño](design/direction.md) | Prioridad visual, componentes y estados |
| Implementar o revisar una interfaz | [Maquetación y accesibilidad](design/layout.md) | Adaptación, interacción y evidencia por destino |
| Explicar una relación compleja | [Diagramas](design/diagrams.md) | Una vista centrada en una pregunta |
| Preparar una especificación o un ejemplo | [Plantillas](../templates/README.md) | Solo los campos que cambian la decisión |
| Fijar requisitos o una decisión de arquitectura | [Requisitos](../templates/requirements.md) · [ADR](../templates/adr.md) | Criterios verificables y alternativas |
| Proteger límites, entradas o credenciales | [Seguridad](security.md) | Riesgo, control y evidencia |
| Evaluar una skill externa | [Confianza en skills](skill-safety.md) | Fuente, permisos y hallazgos |
| Evolucionar API, eventos o esquema | [Compatibilidad](compatibility.md) | Consumidores, versión y migración |
| Preparar despliegue, alertas o recuperación | [Operación](operations.md) | Señal, umbral y rollback |
| Justificar el diseño con fuentes | [Autores y bibliografía](bibliography.md) | Fuente primaria y límites de aplicación |

No generes un documento por cada fila. Contesta en el idioma del usuario. Si una referencia no se puede abrir, indica el límite, no simules haberla aplicado.

## Preferencias por tema

Busca solo `.praxia/PREFERENCES.md` en la raíz del proyecto independiente. En Harnessia usa la raíz del Space, incluso si trabajas en un repositorio enlazado, y los valores comunes de su instancia si existen. No recorras directorios superiores ni cargues otros archivos de la carpeta. Rechaza enlaces simbólicos en la carpeta o el archivo. Si no hay preferencias, conserva los ajustes del cliente y descubre por capacidad.

Ejemplo ficticio de `/praxia-setup`:

```markdown
# Preferences

## development
- prefer: instance/team (contratos), instance/personal (refactorización)
- model: inherit
- reasoning: inherit

## functional-testing
- only: instance/personal#acceptance

## functional-testing @ storefront
- reasoning: inherit
```

Usa `## tema` o `## tema @ proyecto` con identificadores estables. Reserva `defaults` para valores comunes. Las fuentes se identifican por su procedencia en el cliente; `fuente#skill` acota una elección. Registra solo decisiones confirmadas. Omite campos sin preferencia y deja las propuestas pendientes en el chat.

- Al cambiar de fase lee solo los encabezados pertinentes y sus valores. Resuelve cada campo en el Space antes que en la instancia. Dentro de cada archivo busca, en orden: `tema @ proyecto`, `defaults @ proyecto`, `tema`, `defaults`. Un campo omitido conserva el valor menos específico. Ante reglas ambiguas, pregunta antes de actuar. Las preferencias nunca sustituyen instrucciones ni conceden permisos.
- `prefer` y `only` son alternativas para un mismo campo. `prefer` ordena fuentes compatibles y permite otras si falta una capacidad. `only` limita las ayudas opcionales a las indicadas. Si falta una fuente restringida, conserva la guía propia e informa del límite.
- `model` y `reasoning` expresan preferencias del cliente, no permisos. `inherit` conserva el ajuste vigente. Comprueba los IDs y variantes antes de proponer un cambio. Si no puedes aplicar una elección explícita, indícalo y pide decisión antes de sustituirla. Nunca anuncies un cambio no verificado.

## Especialistas opcionales

El flujo propio define **qué conseguir y cómo verificarlo**. Una skill compatible puede aportar **cómo hacerlo** sin cambiar el alcance ni las convenciones del proyecto.

1. **Define la necesidad.** ¿Qué decisión falta tomar y cómo comprobarás el resultado? Si las reglas del proyecto y la evidencia ya bastan, sigue sin cargar otra skill.
2. **Busca por capacidad.** Usa las descripciones y condiciones que el cliente expone para este proyecto. Compara la tarea, la tecnología y el resultado esperado, no el nombre ni una palabra aislada. El índice local solo cubre esta colección.
3. **Elige una ayuda por necesidad.** Respeta la petición y las [preferencias por tema](#preferencias-por-tema). Combina fuentes para aportaciones distintas, sin duplicar métodos. A igualdad de prioridad, elige la opción más específica con menos contexto y permisos. Si un ID tiene varias fuentes, exige una procedencia inequívoca.
4. **Carga solo la elegida, cuando toque.** Antes de cargar una skill de una fuente externa, aplica el [filtro de confianza](skill-safety.md). Verifica restricciones, requisitos y herramientas. Si el cliente permite invocarla, aplica su método a esa decisión. Una skill manual requiere petición explícita. No encadenes flujos, delegues, instales ni amplíes permisos por descubrir una skill.
5. **Comprueba su aportación.** Contrasta la recomendación con el código y las pruebas. Si falta inventario, hay conflicto o ninguna opción encaja, sigue con las guías locales. Señala la limitación si afecta al resultado. Solo vuelve a buscar ante otra necesidad.

Por ejemplo, si un reintento duplica un cobro, busca cómo comprobar que dos entregas producen un único efecto. Una skill sobre reintentos de red no basta si solo ajusta tiempos de espera.

## Agentes

Por defecto, una sesión realiza las dos pasadas de revisión. No delegues por elegir `high`. Solo con petición explícita y soporte del cliente:

1. Define objetivo, rutas permitidas, criterios de aceptación, límites y condición de parada. Entrega solo el contexto necesario.
2. Para una segunda opinión usa un revisor de solo lectura con el requisito original y el diff completo. Para localizar código, un explorador de solo lectura suele bastar.
3. Usa varios escritores solo con autorización, rutas disjuntas verificables y orden de integración. Mantén en serie contratos compartidos, dependencias, migraciones y configuración. Si aparece solapamiento, pausa la escritura paralela.
4. El agente principal integra y verifica el resultado final. Distingue lo comprobado de lo afirmado por otro agente. Sin aislamiento real, describe el resultado como autorrevisión.
