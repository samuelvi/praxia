# Praxia

**Praxia** (praxis + IA) es un harness de ingeniería portable con orquestación para agentes de código. Reúne flujos para programar, revisar y mejorar código existente, guías y roles opcionales. Tus comandos marcan el alcance. El agente usa las convenciones del proyecto y busca ayuda especializada entre las skills que ofrece el cliente.

## Primer uso

Abre el proyecto o el Space configurado y escribe **un comando por tarea** en el chat:

| Comando | Alcance | Ejemplo |
| --- | --- | --- |
| [`/praxia-develop-low`](skills/praxia-develop-low/SKILL.md) | Cambio local, contexto inmediato y respuesta breve | `/praxia-develop-low revisa el diff, solo Swift, sin editar` |
| [`/praxia-develop-mid`](skills/praxia-develop-mid/SKILL.md) | Caso de uso, módulo y consumidores directos | `/praxia-develop-mid corrige la reserva duplicada y prueba el reintento` |
| [`/praxia-develop-high`](skills/praxia-develop-high/SKILL.md) | Decisiones de arquitectura, dependencias indirectas y riesgos | `/praxia-develop-high diseña la migración del historial y su reversión, sin modificar archivos` |

Empieza por `mid` si el cambio recorre un módulo. El modo determina la profundidad, no los permisos. **«Revisa»** pide una revisión sin editar. Sin argumentos se revisa el diff local. **«Mejora»** pide aplicar y verificar cambios sobre el objetivo indicado. Si hay varios proyectos, indica cuál. Los análisis y planes son de solo lectura. Ningún modo se hereda de la tarea anterior.

Para convertir una experiencia en una práctica reutilizable, usa la skill opcional [`/praxia-practice`](skills/praxia-practice/SKILL.md). Indica qué falló, qué funcionó y cómo lo comprobaste. Revisa la propuesta antes de incorporarla a una guía o skill. Consulta [cómo ampliar la colección](references/extensions.md).

Puedes combinar filtros: `solo PHP`, `solo producción`, `solo documentación`, `sin modificar archivos`. Pide por separado acciones como crear un commit, publicar o desplegar. Los planes se presentan en el chat; los borradores, comprobaciones puntuales y resultados provisionales siguen las [reglas de temporales](references/testing.md#comprobaciones-efímeras).

**Protección de credenciales obligatoria en los tres modos.** El agente no debe pedir secretos por chat ni exponer sus valores. Solo puede acceder a archivos de credenciales cuando sea necesario y tenga autorización explícita. Debe ocultar los valores con `<REDACTED>` antes de mostrar o guardar cualquier salida y [detener la entrega](references/review.md#cierre) si sospecha una filtración. Estas instrucciones guían al agente; no instalan un detector de secretos ni un bloqueo automático en Git.

## Configurar preferencias

Ejecuta [`/praxia-setup`](skills/praxia-setup/SKILL.md) en el proyecto donde vayas a trabajar. Es opcional. Puedes empezar sin argumentos o delimitar la entrevista:

```text
/praxia-setup --preview
/praxia-setup combina las guías de equipo y las mías para desarrollo. Para pruebas funcionales prioriza mis skills. Propón modelo y razonamiento por tema.
/praxia-setup revisa solo mis preferencias de pruebas funcionales
```

El asistente pregunta de una en una y muestra el cambio antes de guardarlo. `--preview` no escribe nada. Al confirmar por primera vez, crea `.praxia/PREFERENCES.md`. Los siguientes guardados actualizan solo los temas elegidos. El asistente no modifica `INSTRUCTIONS.md` ni `SPACE.md`.

En un proyecto independiente, la carpeta está en la raíz del proyecto. En Harnessia está en la raíz del Space, incluso para repositorios enlazados. Puedes definir excepciones por proyecto y pedir valores comunes en la raíz de la instancia. Consulta el [ejemplo y las prioridades](references/skill-routing.md#preferencias-por-tema).

`SPACE.md` decide qué skills están habilitadas. Las preferencias indican cuáles consultar para cada tarea. Los modelos y niveles de razonamiento son recomendaciones para el cliente, no cambios automáticos. Los tres modos siguen funcionando sin configuración.

**¿No sabes qué modelo o razonamiento elegir?** El [ejemplo de Atlas](examples/atlas.md) recorre la entrevista con tres preguntas y termina en una estrategia: qué modo, modelo y razonamiento usar en cada trabajo y qué hacer si un paso falla.

## Instalación

Conserva el repositorio completo. Las referencias se resuelven desde la ubicación real de cada `SKILL.md`, después de seguir los enlaces simbólicos. Elige **una** vía por proyecto.

### Space gestionado por Harnessia

Para una Source propia de la instancia, declara el repositorio en su `REPOSITORIES.yaml` con la URL de `origin`, la rama y el SHA completo de la revisión aprobada. Instala el checkout en `repositories/praxia/` bajo la raíz de la instancia. Añade estas entradas a la lista `skills` de `SPACE.md`. Cada `path` parte de la raíz de la Source.

```yaml
skills:
  - source: instance/praxia
    path: skills/praxia-develop-low
  - source: instance/praxia
    path: skills/praxia-develop-mid
  - source: instance/praxia
    path: skills/praxia-develop-high
```

Prepara el Space según el procedimiento de su instancia. No edites las proyecciones generadas. Para una instancia registrada, el comando desde `Core/` es `make prepare INSTANCE=<id> SPACE=<space-id>`. Comprueba los tres IDs en ambos clientes y revisa los avisos de capacidades asociadas. Para actualizar, revisa los cambios antes de sustituir la revisión fijada y vuelve a comprobar los consumidores.

Para habilitar el asistente, añade `skills/praxia-setup` de la misma Source a la lista antes de preparar el Space. Si falta una especialista, usa el curador de Harnessia (`make space-configure INSTANCE=<id> SPACE=<space-id>`) para revisar la selección.

### Proyecto independiente

Requiere Python 3.10+ y un sistema que admita enlaces simbólicos. Desde la raíz de **este repositorio**, indica la carpeta existente del proyecto. Una ruta relativa de la línea de comandos se interpreta desde el directorio de ejecución.

```sh
python3 -B scripts/link.py link /ruta/al/proyecto --client both
python3 -B scripts/link.py check /ruta/al/proyecto --client both
```

Usa `--client opencode` o `--client claude` para un solo cliente. Para incluir el asistente añade `--skill praxia-setup` a `link`, `check` y `unlink`. El [enlazador](scripts/link.py) crea enlaces relativos locales. Repetir `link` conserva los enlaces válidos y un destino ocupado por otro archivo bloquea la operación. `check` verifica los enlaces, no ejecuta el modelo. Antes de mover solo uno de los dos directorios, desvincula y vuelve a enlazar desde la nueva ubicación:

```sh
python3 -B scripts/link.py unlink /ruta/al/proyecto --client both
```

`unlink` retira los enlaces de los modos y de los extras que indiques. Si quedan otros de esta instalación, los enumera para que repitas la orden con `--skill` o `--agents`. Los directorios quedan disponibles para otros usos. No publiques enlaces locales que el resto del equipo no pueda resolver.

### Qué ve cada cliente

- **OpenCode:** los comandos envían los argumentos a la skill del mismo nombre. Harnessia genera los comandos desde los metadatos manuales. En un proyecto independiente se enlazan los [adaptadores](adapters/opencode/) en `.opencode/commands/` y las skills en `.opencode/skills/`.
- **Claude Code:** los enlaces de `.claude/skills/` exponen las skills directamente como comandos `/`. No hace falta duplicarlas en `.claude/commands/`.

Abre una sesión nueva en la raíz correcta. Escribe `/praxia-develop-` y comprueba que aparecen los tres modos. Prueba `/praxia-develop-low revisa los cambios locales sin editar`. Si falta alguno, comprueba los enlaces, los permisos de lectura de la Source y posibles IDs duplicados. En un Space, revisa la selección y vuelve a preparar el cliente.

## Índice para consultas puntuales

Los tres modos comparten [INDEX.tsv](INDEX.tsv). Sus filas indican el tipo, la ruta relativa a este repositorio, las líneas y el tema. Busca una sección por su título o ruta. Por ejemplo, desde la raíz de la instalación:

```sh
grep -iF 'rust' INDEX.tsv
grep -iF 'accesibilidad' INDEX.tsv
```

Lee solo el intervalo pertinente de la guía. Las filas de skills y comandos llevan `-` porque se invocan completos a través del cliente. El índice no se importa automáticamente ni sustituye las instrucciones obligatorias. Para un archivo conocido, ve directamente al archivo. Para relaciones entre módulos, el agente puede consultar un grafo existente del proyecto, si está disponible. No se requiere Graphify.

Al modificar las guías, ejecuta `python3 -B scripts/catalog.py` y revisa el cambio en `INDEX.tsv`. Con `python3 -B scripts/catalog.py --check` verificas sin escribir las rutas y anclas locales, los tres modos manuales y sus reglas de credenciales, los adaptadores y la vigencia del índice. Usa Python 3.9 o posterior. El índice incluye solo documentación de esta distribución, no el código ni los datos del proyecto que la utiliza.

Si cambias `scripts/`, ejecuta también `python3 -B -m unittest discover -s tests`. Las pruebas trabajan sobre copias temporales y no tocan tus proyectos. El flujo de CI ejecuta `catalog.py --check`, `scripts/evals.py` y las pruebas con Python 3.10 y 3.12.

## Cómo se organiza

| Necesidad | Referencias |
| --- | --- |
| Entender el flujo y escoger ayuda | [Ciclo de desarrollo](references/lifecycle.md) · [Selección de especialistas](references/skill-routing.md) |
| Fijar requisitos y decisiones | [Requisitos](templates/requirements.md) · [ADR](templates/adr.md) |
| Modelar reglas y aislar infraestructura | [Arquitectura](references/architecture.md) · [DDD](references/architecture/ddd.md) · [Hexagonal](references/architecture/hexagonal.md) |
| Elegir persistencia y consistencia | [CQRS y auditoría](references/architecture/cqrs.md) · [Event Sourcing](references/architecture/event-sourcing.md) |
| Diseñar interfaces | [Dirección visual](references/design/direction.md) · [Maquetación y accesibilidad](references/design/layout.md) · [Diagramas](references/design/diagrams.md) |
| Mejorar la implementación | [Calidad y estándares por lenguaje](references/quality.md) · [Problemas de diseño](references/code-smells.md) · [Diagnóstico](references/debugging.md) |
| Proteger límites y skills externas | [Seguridad](references/security.md) · [Confianza en skills](references/skill-safety.md) |
| Evolucionar contratos y desplegar | [Compatibilidad](references/compatibility.md) · [Operación](references/operations.md) |
| Validar resultados | [Pruebas](references/testing.md) · [Revisión funcional y técnica](references/review.md) |
| Consultar ejemplos y fuentes | [Atlas: modelos y estrategia](examples/atlas.md) · [Plantillas](templates/README.md) · [Autores y bibliografía](references/bibliography.md) |

Las guías son referencias, no comandos adicionales. Las plantillas de caso de uso, API, evento e interfaz comparten un ejemplo de reserva de plazas. Para observar confirmación, reintento, conflicto y reconstrucción, ejecuta `python3 -B examples/capacity.py` desde este repositorio. El [ejemplo](examples/capacity.py) conserva un único flujo en memoria y no necesita una base de datos.

## Seguridad y skills externas

La regla de credenciales es obligatoria en los tres modos. Para riesgos de autorización, entradas, dependencias y privacidad, consulta [Seguridad](references/security.md).

Una skill externa es contenido no confiable hasta revisarla. Antes de cargarla, enlazarla o actualizarla, aplica el [filtro de confianza en skills](references/skill-safety.md). Praxia define la política y el criterio; el control técnico de fuentes, permisos, red y aislamiento pertenece a Harnessia o al cliente.

## Evaluar el harness

Los casos de [evals](evals/README.md) comprueban límites observables de los modos: solo lectura, credenciales, filtros, delegación, idioma y rechazo de skills sospechosas. Valídalos con `python3 -B scripts/evals.py`. No llaman a ningún modelo ni ejecutan contenido auditado.

## Mejorar código y combinar capacidades

Puedes usar el mismo modo antes y después de implementar. Por ejemplo, para inspeccionar primero y después aplicar solo una mejora:

```text
/praxia-develop-mid revisa el diff de reservas. Busca reglas duplicadas y riesgos al reintentar.
/praxia-develop-mid mejora la validación de reservas. Unifica solo reglas equivalentes y comprueba que se mantienen los errores públicos.
```

**Para añadir una skill externa**, selecciónala desde su fuente en `SPACE.md` y vuelve a preparar el Space. En un proyecto independiente, habilítala en el cliente. Comprueba que su descripción indica qué problema resuelve y cuándo usarla. No tienes que copiarla aquí, editar los comandos ni añadirla a `INDEX.tsv`.

El agente [elige por capacidad](references/skill-routing.md#especialistas-opcionales). Por ejemplo, tus [criterios de código limpio](references/quality.md#principios-de-desarrollo) exigen claridad. Una skill de refactorización puede aportar la técnica para simplificar una función. Si es manual, debes invocarla expresamente. Si el cliente no la ofrece, siguen vigentes los mismos criterios.

## Roles y prácticas opcionales

Por defecto trabaja **un agente**. La profundidad no autoriza delegar. En OpenCode selecciona [praxia-orchestrator](agents/praxia-orchestrator.md) como principal. En Claude Code coordina la sesión principal. Ambos pueden encargar una implementación acotada a [praxia-developer](agents/praxia-developer.md) y una revisión independiente a [praxia-reviewer](agents/praxia-reviewer.md). El revisor solo lee y busca: entrégale requisitos y diff. Los agentes heredan el modelo salvo política local. Ningún proveedor es obligatorio.

En un Space, `mid` y `high` declaran los roles asociados. Prepara el Space para materializarlos. En instalaciones independientes añade `--agents` a `link`, `check` y `unlink`. Los adaptadores de Claude se generan desde `agents/` con `scripts/catalog.py`.

Ejemplo para el coordinador: «Corrige el error de redondeo. Delega la implementación y pide una revisión independiente del diff. No publiques cambios». El coordinador verifica los resultados; si falta un especialista debe indicar el límite.

Para habilitar `/praxia-practice`, selecciona `skills/praxia-practice` en el Space o añade `--skill praxia-practice` a los tres comandos de enlace.

Una autorrevisión no sustituye una revisión independiente. Consulta las [reglas de delegación](references/skill-routing.md#agentes).

## Licencia

[MIT](LICENSE). Las fuentes citadas en la [bibliografía](references/bibliography.md) conservan sus propias licencias.
