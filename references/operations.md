# Operación y fiabilidad

Un cambio no termina al integrarlo si cambia lo que ocurre en producción. Aplica esta guía cuando el trabajo afecte despliegue, datos persistentes, disponibilidad, rendimiento o recuperación. En un cambio local sin efecto operativo, basta indicar que no aplica.

## Observabilidad

- Define una señal observable para cada comportamiento crítico: petición, trabajo, error, latencia, cola o efecto persistido.
- Usa logs estructurados con identificadores de correlación. No registres secretos ni datos personales innecesarios.
- Mide latencia, tasa de error y saturación en el límite que posee la operación. Un panel sin acción asociada no es observabilidad.
- Comprueba que un fallo se detecta antes que el usuario lo reporte, cuando el riesgo lo justifique.

## Objetivos de servicio

- Define SLI como una proporción medible: disponibilidad, latencia, frescura o éxito de una operación.
- Fija un SLO solo si hay una decisión asociada: alerta, coste, prioridad de corrección o ventana de error.
- Revisa el presupuesto de error antes de aumentar carga o frecuencia de despliegue.
- Distingue objetivo interno de compromiso contractual. No prometas un SLO sin medición y capacidad de respuesta.

## Despliegue y rollback

- Declara prerequisitos, orden de cambios, versión esperada y criterio de éxito antes de desplegar.
- Separa cambios de esquema destructivos de cambios de código. Amplía primero, migra después y retira al final cuando haya consumidores.
- Define umbral de fallo y acción de recuperación: detener despliegue, revertir tráfico, restaurar versión o corregir adelante.
- Verifica versión desplegada, comportamiento crítico y salud tras el despliegue. Un despliegue verde no demuestra corrección.
- Prefiere mecanismos reversibles: flag, despliegue gradual o ruta paralela. Un flag necesita propietario y fecha de retirada.

## Migraciones irreversibles

- Toma copia o punto de restauración verificable antes de modificar datos sin vuelta atrás.
- Prueba la migración con una muestra representativa y mide tiempo, bloqueo y espacio.
- Define qué ocurre si se interrumpe a mitad. La operación debe ser repetible o registrar el punto exacto de continuación.
- Documenta cómo restaurar y quién puede autorizarlo. No relies en «volver a desplegar» para recuperar datos perdidos.

## Feature flags y configuración

- Trata cada flag como deuda temporal: valor por defecto seguro, propietario, alcance y retirada planificada.
- Valida configuración al arranque. Un valor ausente no debe caer en un modo inseguro ni silencioso.
- Separa configuración de secretos. Un secreto no va en código, flag ni log.
- Comprueba la combinación de flags activos, no solo cada uno por separado.

## Incidentes y postmortem

- Durante un incidente, prioriza mitigar impacto y comunicar estado. Registra hipótesis y acciones con hora.
- Declara responsable de coordinación y canal único cuando el alcance lo justifique.
- Tras resolverlo, escribe postmortem breve: impacto, detección, cronología, causa, acciones y responsable. Sin busca de culpables.
- Convierte cada acción en comprobación verificable o cambio acotado. Un postmortem sin seguimiento se repite.

## Runbooks

Un runbook existe para una operación repetible o urgente. Incluye disparador, prerequisitos, pasos exactos, comprobación de éxito, fallo esperado y contacto o autorización. Pruébalo en un entorno seguro si el riesgo lo permite. Si un paso exige otra autorización, indícalo antes de ejecutarlo.
