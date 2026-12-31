# Java

Consulta primero las convenciones del proyecto, la versión de Java declarada, el framework y la configuración de análisis. Esta ficha complementa esas reglas; no las sustituye.

- Usa nombres del dominio y tipos que expresen la regla. Evita `String` y `Map` para conceptos con validaciones propias.
- Prefiere inmutabilidad en valores y colecciones devueltas. Comparte efectos y estado mutable solo con límites claros.
- Trata las excepciones como parte del contrato: no captures `Exception` genéricamente ni silencies fallos con `catch` vacío.
- Evita `null` como valor de negocio. Usa `Optional` en retornos de búsqueda cuando encaje con el proyecto; no lo uses como campo ni parámetro.
- Cierra recursos con try-with-resources. No mezcles bloqueo de E/S con lógica de dominio en la misma unidad.
- Limita `static`, herencia profunda y acceso por reflexión. Prefiere composición e interfaces pequeñas cuando cambian las dependencias.
- Usa los controles del proyecto: compilador, formatter, SpotBugs, Error Prone o Sonar según existan. No desactives reglas para ocultar avisos.
- Prueba comportamiento observable y fallos; evita verificar detalles privados con reflexión.

Fuente de referencia: [Java Language Specification](https://docs.oracle.com/javase/specs/) y [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html) cuando el proyecto no defina otro estilo.
