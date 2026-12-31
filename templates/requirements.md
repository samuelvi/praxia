# Requisitos

Completa solo lo que cambia una decisión. Sustituye el ejemplo ficticio por el caso real.

## Problema

Un usuario con reserva previa no puede modificar la fecha sin perder la plaza actual. Hoy debe cancelar y volver a reservar.

## Usuarios y contexto

Usuarios con una reserva confirmada que necesitan cambiar la fecha desde la web. El cambio ocurre antes del inicio de la sesión.

## Alcance

- Modificar fecha de una reserva vigente.
- Conservar la plaza anterior solo si la nueva fecha se confirma.

## Exclusiones

- No cambia el pago ni la facturación en esta entrega.
- No permite cambio de titular.

## Criterios de aceptación

- Dado una reserva confirmada y una fecha nueva disponible, al confirmar se conserva un único efecto y la reserva queda en la nueva fecha.
- Si la fecha nueva no está disponible, la reserva original permanece intacta y se muestra un error específico.
- Un reintento de la misma solicitud no duplica reservas ni movimientos.

## Riesgos y supuestos

- Supuesto: la fecha nueva se valida en el servidor.
- Riesgo: dos solicitudes concurrentes para la misma plaza.

## Evidencia prevista

Prueba funcional del cambio y del conflicto; prueba de reintento; revisión del contrato público.
