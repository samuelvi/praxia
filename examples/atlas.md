# Atlas: de tres preguntas a una estrategia

Ejemplo ficticio y didáctico de [`/praxia-setup`](../skills/praxia-setup/SKILL.md) y los tres modos de desarrollo. El proyecto, las fuentes y las respuestas son inventados. Los modelos son una ilustración de diciembre de 2026: comprueba en tu cliente qué IDs y niveles de razonamiento admite antes de copiarlos.

## Situación

Atlas es una aplicación de reservas para sesiones con plazas limitadas. Tiene tres trabajos pendientes:

1. **Un texto confuso.** El botón dice «Enviar» y debería decir «Reservar plaza».
2. **Un aviso que falta.** El formulario no explica qué ocurre cuando se agotan las plazas.
3. **Un fallo grave.** Si se pierde la respuesta del servidor, la persona vuelve a pulsar y Atlas crea dos reservas.

No tienen el mismo riesgo. Un texto se corrige en un minuto. Una reserva duplicada deja a otra persona sin plaza y obliga a reparar datos. Usar el mismo modelo y la misma profundidad para todo sería caro en el primero o arriesgado en el tercero.

## La entrevista

El equipo ejecuta `/praxia-setup --preview`. El asistente revisa primero el proyecto y después pregunta **de una en una**, con una recomendación y su motivo.

### Pregunta 1: ¿qué temas configuramos?

> **Asistente:** Recomiendo desarrollo, pruebas funcionales y contratos de datos. El fallo de las reservas afecta a los tres. ¿Añadimos otro?
>
> **Equipo:** Sí, tareas acotadas, para textos y ajustes pequeños.

**Qué decide:** dónde merece la pena una preferencia propia. Lo que no se configure conserva los ajustes del cliente.

### Pregunta 2: ¿qué fuentes usamos en cada tema?

> **Asistente:** Para desarrollo y datos recomiendo combinar las guías del equipo, que conocen los contratos, con las tuyas de refactorización. Para pruebas funcionales veo una skill específica, `acceptance`. ¿La usamos en exclusiva?
>
> **Equipo:** Sí. En pruebas, solo esa.

**Qué decide:** `prefer` ordena las fuentes y permite otras si falta una capacidad. `only` excluye las demás ayudas opcionales. Se reserva `only` para cuando mezclar métodos daría resultados incoherentes.

### Pregunta 3: ¿qué priorizas en cada tema: coste, rapidez o fiabilidad?

> **Asistente:** Recomiendo fiabilidad en los contratos de datos, porque un error ahí es difícil de revertir. En tareas acotadas, coste y rapidez. En el resto, equilibrio.
>
> **Equipo:** De acuerdo.

**Qué decide:** el modelo y el razonamiento. La pregunta no es «¿cuál es el mejor modelo?», sino «¿cuánto cuesta equivocarse aquí?».

## Conclusión

### Qué modelo y razonamiento usar

| Trabajo en Atlas | Coste de equivocarse | Modo | Perfil | Modelo ilustrativo | Razonamiento |
| --- | --- | --- | --- | --- | --- |
| Cambiar el texto del botón | Bajo, se ve y se corrige | `low` | Rápido | Claude Haiku 5.5 | `inherit` |
| Avisar de que no quedan plazas | Medio, afecta a un módulo | `mid` | Equilibrado | Claude Sonnet 5.6 | `medium` |
| Probar el recorrido de reserva | Medio, una prueba débil oculta fallos | `mid` | Equilibrado | Claude Sonnet 5.6 | `medium` |
| Evitar reservas duplicadas | Alto, daña datos y es difícil de revertir | `high` | Razonador | Claude Opus 5.6 | `high` |

- **El modo y el modelo son decisiones distintas.** El modo fija cuánto se investiga y se comprueba. El modelo y el razonamiento fijan con qué capacidad. Elegir `high` no cambia de modelo, y un modelo potente no sustituye las comprobaciones.
- **Se elige por perfil, no por marca.** Si usas otro proveedor, conserva el perfil y busca su equivalente.
- **`inherit` es una respuesta válida.** En una tarea pequeña basta el ajuste vigente. Úsalo también si no puedes confirmar que el modelo admite un nivel.

### Preferencias resultantes

Con `--preview` el asistente solo muestra este borrador. Al repetir sin esa opción y confirmar, lo guarda en `.praxia/PREFERENCES.md`:

```markdown
# Preferences

## development
- prefer: instance/team (contratos), instance/personal (refactorización)
- model: anthropic/claude-sonnet-5-6
- reasoning: medium

## functional-testing
- only: instance/personal#acceptance
- model: anthropic/claude-sonnet-5-6
- reasoning: medium

## data-contracts
- prefer: instance/team (contratos), instance/personal (refactorización)
- model: anthropic/claude-opus-5-6
- reasoning: high

## bounded-tasks
- model: anthropic/claude-haiku-5-5
- reasoning: inherit
```

Este archivo **recomienda, no cambia el modelo**. Selecciónalo en el cliente antes de empezar cada paso. Los modos tampoco se guardan aquí: se invocan en cada tarea. Consulta [cómo se resuelven las preferencias](../references/skill-routing.md#preferencias-por-tema).

### Estrategia para el fallo grave

El modelo más capaz se concentra donde se decide y se revisa. La implementación, con el contrato ya cerrado, usa el perfil equilibrado.

| Paso | Petición | Modelo | Se avanza cuando… |
| --- | --- | --- | --- |
| 1. Decidir | `/praxia-develop-high diseña cómo evitar reservas duplicadas al reintentar, sin modificar archivos` | Razonador | Está escrito qué identifica una solicitud y qué responde un reintento |
| 2. Implementar | `/praxia-develop-mid implementa el diseño acordado en el módulo de reservas` | Equilibrado | La prueba que reproducía el duplicado falla antes y pasa después |
| 3. Probar | `/praxia-develop-mid prueba el recorrido de reserva con una respuesta perdida` | Equilibrado | Dos entregas de la misma solicitud dejan una sola reserva |
| 4. Revisar | `/praxia-develop-high revisa el diff final, sus fallos parciales y la reversión, sin editar` | Razonador | No quedan bloqueos y los límites están declarados |

La comprobación decisiva incluye un contraejemplo: dos personas que piden una plaza cada una son **dos** solicitudes legítimas, aunque los datos se parezcan. [capacity.py](capacity.py) muestra este comportamiento en memoria: el reintento devuelve la misma revisión y una solicitud distinta, hecha con datos antiguos, recibe un conflicto.

### Qué hacer si un paso falla

Cambia una sola cosa cada vez y en este orden:

1. **Mejora la evidencia.** Reproduce el fallo, acota el caso o aporta el contrato que faltaba. Un modelo mayor no compensa un requisito ausente.
2. **Sube el razonamiento** un nivel si el cliente lo admite y el problema ya está bien descrito.
3. **Cambia de modelo** si sigue sin resolverlo. Entrega el contrato, la evidencia y lo descartado, no toda la conversación.
4. **Detente y pregunta** si falta una decisión de negocio o hay riesgo de perder datos.

Cuando el contrato quede cerrado, vuelve al perfil equilibrado.

### Límites

- **Falta la skill `acceptance`.** Como el tema usa `only`, el agente no la sustituye por otra fuente. Sigue las guías propias e informa del límite. Con `prefer` podría buscar otra compatible.
- **El modelo elegido no está disponible.** El agente lo indica y pide una decisión. No cambia de proveedor en silencio.
- **El paso 4 no es una revisión independiente** si lo hace la misma sesión que implementó. Para una segunda opinión, pide expresamente el rol [praxia-reviewer](../agents/praxia-reviewer.md).

## Aplícalo a tu proyecto

1. Enumera tus trabajos pendientes y pregunta cuánto cuesta equivocarse en cada uno.
2. Asigna un perfil: rápido, equilibrado o razonador.
3. Ejecuta `/praxia-setup --preview` y contrasta la propuesta con tu lista.
4. Tras varias tareas, ajusta con resultados: baja de perfil donde siempre acierta y sube donde repites correcciones.
