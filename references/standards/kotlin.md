# Kotlin

Consulta primero las convenciones del proyecto, la versión de Kotlin, el framework y los controles configurados. Esta ficha no impone un estilo si el proyecto ya tiene uno.

- Usa `data class` y `value class` para valores con reglas claras. Evita convertirlas en bolsas mutables sin invariantes.
- Prefiere `val` y colecciones inmutables. Una colección expuesta como mutable en un contrato compartido es un riesgo.
- Trata la nulabilidad como parte del contrato. No conviertas un valor ausente en `!!` ni en valor plausible para callar errores.
- Usa `sealed` para estados finitos y `when` exhaustivo. Evita ramas `else` que oculten un estado nuevo.
- Separa corrutinas y suspensión de la lógica de dominio. Propaga cancelación y no captures `CancellationException` como error de negocio.
- Cuida el alcance de extensiones, operadores e `infix`: simplifican solo si el nombre y el receptor dejan claro el coste.
- Activa y respeta los avisos del compilador, formatter y análisis estático disponibles. No uses supresiones globales.
- Prueba comportamiento observable, incluidos errores y cancelación cuando correspondan.

Fuentes: [Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html) y [Kotlin coroutines guide](https://kotlinlang.org/docs/coroutines-guide.html).
