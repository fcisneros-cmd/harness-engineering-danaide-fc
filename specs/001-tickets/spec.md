# Spec 001 · MDA-1: Crear y consultar tickets

## Problema

Los agentes de soporte necesitan cargar los pedidos de los clientes en un solo lugar y encontrarlos
después. Sin eso no hay nada que asignar, responder, escalar ni medir. Es la base de todas las fases
siguientes.

## Alcance

**Entra:**

- Crear un ticket en nombre de un cliente.
- Consultar un ticket.
- Listar tickets, con filtros opcionales por estado, prioridad y nivel.

**Queda afuera (llega en otras fases o nunca):**

- Modificar o borrar tickets: no hay edición en esta fase y nunca se borran tickets.
- Asignar, responder, escalar y cerrar (MDA-2, MDA-3 y MDA-5).
- Cálculo y marca de vencimientos de SLA (MDA-4 y MDA-6).
- Paginación del listado.

## Datos de un ticket

- **Los carga el agente:** nombre del cliente, email del cliente, categoría (texto libre),
  prioridad (`critica`, `alta`, `media` o `baja`) y descripción (hasta 2000 caracteres).
- **Los pone el sistema:** identificador, estado, nivel y fecha y hora de creación.

## Criterios de aceptación

**Crear**

- **R1.** When un agente crea un ticket con todos los datos válidos, the system shall guardarlo y
  devolverlo completo.
- **R2.** When el sistema crea un ticket, the system shall asignarle un identificador único, estado
  abierto, nivel 1 y la fecha y hora de creación.
- **R3.** If falta el nombre del cliente, el email, la categoría, la prioridad o la descripción,
  then the system shall rechazar la creación y no guardar el ticket.
- **R4.** If la prioridad no es `critica`, `alta`, `media` ni `baja` (sin distinguir mayúsculas),
  then the system shall rechazar la creación y no guardar el ticket. When llega con mayúsculas, the
  system shall guardarla en minúscula.
- **R5.** If el email del cliente no tiene formato de email, then the system shall rechazar la
  creación y no guardar el ticket.
- **R6.** If la descripción está vacía o supera los 2000 caracteres, then the system shall rechazar
  la creación y no guardar el ticket. Con exactamente 2000 caracteres se acepta.
- **R7.** If el pedido trae identificador, estado, nivel o fecha de creación, then the system shall
  ignorarlos y usar los suyos.
- **R14.** When el sistema crea un ticket, the system shall recortar los espacios al principio y al
  final de los textos; if un texto obligatorio queda vacío, then the system shall rechazar la
  creación y no guardar el ticket.

**Consultar**

- **R8.** When se consulta un ticket existente, the system shall devolverlo con los mismos datos con
  que se creó.
- **R9.** If el identificador consultado no corresponde a ningún ticket, then the system shall
  indicar que no existe.

**Listar**

- **R10.** When se listan tickets sin filtros, the system shall devolver todos, del más nuevo al más
  viejo; entre tickets creados en el mismo instante, por identificador.
- **R11.** When se listan tickets con filtros de estado, prioridad o nivel, the system shall
  devolver solo los que cumplen todos los filtros dados, y una lista vacía si ninguno cumple.
- **R12.** If un filtro trae un valor no permitido, then the system shall rechazar el pedido.

**Persistencia**

- **R13.** When el sistema se reinicia, the system shall conservar los tickets creados antes.

## Supuestos

- Todos los datos de prueba son sintéticos (por ejemplo, `ana.prueba@example.com`).
- Sin login: en esta fase no se registra qué agente creó el ticket.

## Preguntas abiertas

- Resueltas al planificar: orden en el mismo instante (R10), prioridad con mayúsculas (R4) y
  espacios sobrantes (R14).
