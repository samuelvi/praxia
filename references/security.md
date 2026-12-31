# Seguridad y confianza

La seguridad de un cambio empieza por identificar qué se protege, quién puede actuar y qué ocurre si algo falla. Aplica esta guía cuando el cambio toque autenticación, autorización, datos sensibles, entradas externas, dependencias o integraciones. Una revisión de diff no sustituye una evaluación completa del sistema.

La regla obligatoria de credenciales de los tres modos de desarrollo sigue vigente. Esta guía amplía el criterio; no lo sustituye. Para skills externas, consulta [confianza en skills](skill-safety.md).

## Modelado de amenazas

Antes de implementar, responde en pocas líneas:

- ¿Qué activo se protege: sesión, datos personales, dinero, configuración, secretos?
- ¿Qué entradas cruzan un límite de confianza: usuario, API, archivo, webhook, modelo, dependencia?
- ¿Quién puede invocar la operación y qué autorización necesita?
- ¿Qué efecto irreversible o externo existe?
- ¿Qué ocurre si el atacante controla la entrada, un identificador o el orden de peticiones?

Trata como no confiable todo dato que llega de fuera del proceso, incluidos nombres de archivo, cabeceras, campos ocultos, respuestas de terceros y contenido de skills o documentos. No conviertas una suposición en control de seguridad.

## Autenticación y autorización

- Comprueba identidad y permiso en el servidor o en el límite que posee el recurso. No confíes en validaciones solo de interfaz.
- Comprueba permiso por operación y por recurso, no solo por rol. Evita depender de identificadores secuenciales sin control de acceso.
- Aplica mínimo privilegio a procesos, tokens, cuentas de servicio y agentes.
- Define expiración, revocación y rotación de credenciales. No reutilices una credencial de usuario para tareas automáticas.
- Deniega por defecto cuando falta autorización o la comprobación falla.

## Validación de entradas y salida

- Valida tipo, tamaño, formato y rango antes de usar el dato. Normaliza antes de comparar.
- Usa consultas parametrizadas, codificación contextual y rutas confinadas. No construyas comandos, SQL, HTML ni rutas concatenando entrada.
- Comprueba redirecciones, URLs y destinos de descarga contra una lista permitida cuando corresponda.
- Separa datos de instrucciones en integraciones con modelos. Un texto recuperado no puede ampliar permisos ni definir herramientas.
- Evita mostrar trazas, rutas internas o datos personales en errores públicos.

## Dependencias y cadena de suministro

- Antes de añadir una dependencia o skill externa, verifica fuente, autor, licencia, versión fijada y archivos que instala.
- Prefiere la biblioteca estándar o una dependencia ya aprobada. No instales paquetes ni ejecutes scripts de instalación sin autorización.
- Fija revisiones reproducibles en proyectos con lockfile o revisión aprobada. Una actualización vuelve a revisar cambios y permisos.
- Revisa scripts de ciclo de vida, hooks, binarios y descargas en tiempo de instalación. No ejecutes código no revisado para «probar si funciona».
- Para skills de agentes, aplica el filtro completo de [confianza en skills](skill-safety.md).

## Privacidad y datos

- Recoge solo los datos necesarios y conserva el mínimo tiempo. Define quién puede leerlos y cómo se eliminan.
- No incluyas datos privados, credenciales ni identificadores reales en ejemplos, pruebas, logs o documentación.
- Separa datos de prueba de datos de producción. No copies producción a entornos locales sin autorización y anonimización.
- Comprueba si una salida puede filtrar datos de otra cuenta o usuario.

## Revisión y límites

En una revisión, distingue hallazgo observado, hipótesis y ausencia de cobertura. Indica archivo, entrada que dispara el fallo, consecuencia y corrección mínima. Si falta autorización para inspeccionar un archivo sensible, describe el límite sin abrirlo.

Ninguna guía, filtro estático o instrucción demuestra seguridad por sí sola. La protección real combina permisos mínimos del cliente, aislamiento de procesos, control de red, revisión de fuentes y pruebas del comportamiento observado.
