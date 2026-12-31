# Ampliar el catálogo sin acoplar proyectos

## Elegir dónde vive una práctica

- Una excepción de un proyecto se mantiene en sus instrucciones locales.
- Una regla breve con un responsable claro amplía la guía que ya cubre esa decisión.
- Un procedimiento repetible con criterio de activación, límites y comprobación propios puede convertirse en una skill manual.
- Una capacidad externa se selecciona desde su fuente original. Antes de cargarla, aplica el [filtro de confianza en skills](skill-safety.md): procedencia, licencia, revisión fijada, archivos, permisos y revisión estática. Repítelo al actualizar. Si falta un dato o hay un hallazgo crítico, sigue el flujo local o explica el límite. No copies el catálogo ni actives integraciones por defecto.

## Convertir experiencia en una regla

Ejemplo ficticio: una importación con reintentos creó registros duplicados. Si la operación dispone de una clave estable, prueba dos entregas de la misma solicitud y verifica un único efecto duradero. Como contraejemplo, dos solicitudes distintas con el mismo contenido pueden ser legítimas. No deduzcas identidad a partir del contenido sin un contrato que lo permita.

Para registrar una lección, indica cuándo se aplica, cuándo no, qué hacer, qué señal demuestra el resultado y de dónde viene la evidencia. Omite nombres, rutas privadas, datos personales y material confidencial. Distingue la experiencia propia de hipótesis y referencias externas.

## Añadir una skill propia

1. Elige un ID único en minúsculas con prefijo `praxia-`. Crea `skills/<id>/SKILL.md` con `name` igual al ID, `description` de una línea y `disable-model-invocation: true`. Describe la entrada, los límites y la condición de cierre. Usa enlaces relativos desde el archivo real.
2. Crea `adapters/opencode/<id>.md` siguiendo el [adaptador de ejemplo](../adapters/opencode/praxia-practice.md). Repite la descripción exacta y pasa `$ARGUMENTS` una sola vez. Claude Code usa la skill directamente.
3. Añade el comando entre acentos graves al README. Regenera el catálogo y comprueba los enlaces. Prueba un caso aplicable y otro en que la skill deba abstenerse.
4. En un Space, selecciona explícitamente la nueva ruta. En una instalación independiente usa `--skill <id>`. Añadir un archivo al catálogo no lo activa en todos los proyectos.
