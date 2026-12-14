# Backlog: el setlist

Fases chicas, en orden de implementación, una por historia. Se marca cada fase al mergear su PR y
el orden se revisa entre fase y fase.

- [ ] **001 · MDA-1** Crear y consultar tickets: cliente, categoría, prioridad y descripción; el
  ticket nace abierto y en nivel 1.
- [ ] **002 · MDA-2** Asignar y responder tickets: asignar a un agente y registrar respuestas.
- [ ] **003 · MDA-3** Cerrar tickets.
- [ ] **004 · MDA-4** SLA por prioridad: vencimientos de primera respuesta y de resolución.
- [ ] **005 · MDA-5** Escalar de nivel (1, 2 y 3).
- [ ] **006 · MDA-6** SLA vencido: marcar el ticket y escalarlo.
- [ ] **007 · MDA-7** Reportes para operaciones: abiertos por nivel y cumplimiento de SLA.

## Por qué este orden

Primero el ciclo de vida completo del ticket (crear, asignar, responder, cerrar) y después lo que
depende de él: los SLA necesitan tickets con respuestas y cierres para medirse, el escalamiento
automático por SLA vencido necesita el SLA y el escalamiento manual, y los reportes necesitan todo
lo anterior.
