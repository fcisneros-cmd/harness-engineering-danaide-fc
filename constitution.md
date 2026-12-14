# Constitución: Mesa de Ayuda

Los acuerdos del proyecto. Cambian poco y solo con acuerdo del equipo.

## Para quién es

Una API para gestionar tickets de soporte con SLA y escalamiento. La usan:

- **Agentes de soporte de nivel 1, 2 y 3**: crean, consultan, asignan, responden, escalan y cierran
  tickets.
- **Supervisores y operaciones**: miran cómo viene el trabajo (tickets abiertos por nivel y
  cumplimiento de SLA).

Los clientes no usan la API directamente: un agente carga el ticket en su nombre.

## Qué queda afuera

- **Interfaz web**: solo API por ahora. Si hace falta, entra después como historia nueva.
- **Login y contraseñas**: no hay autenticación real. Quien actúa se identifica con un dato simple
  (por ejemplo, un id de agente).
- **Notificaciones**: sin emails, SMS ni avisos. Los vencimientos de SLA quedan marcados en el
  ticket.
- **Adjuntos**: tickets y respuestas son solo texto.

## Stack

- Python con FastAPI.
- PostgreSQL como base de datos.
- pytest para las pruebas.
- Todo corre con Docker Compose.

## Prioridades y SLA

Cuatro prioridades. Los tiempos son horas corridas, sin calendario laboral, y se cuentan desde que
se crea el ticket.

| Prioridad | Primera respuesta | Resolución |
|---|---|---|
| Crítica | 1 h | 4 h |
| Alta | 4 h | 24 h |
| Media | 8 h | 72 h |
| Baja | 24 h | 120 h |

Niveles de atención: 1, 2 y 3. Todo ticket nace en nivel 1.

## Reglas de calidad

1. **Spec antes de código**: ninguna fase se programa sin su `specs/NNN-<tema>/spec.md` aprobado.
2. **Un test por criterio**: cada criterio de aceptación del spec tiene al menos un test en pytest.
3. **Solo datos sintéticos**: nunca datos reales de personas ni de sistemas.
4. **PR revisado por otro**: cada fase cierra con un PR al `main` del fork que revisa otra persona
   antes del merge.

## Cómo trabajamos

- Una rama por fase, con la clave de la historia en el nombre (por ejemplo, `MDA-1-tickets`).
- El orden de las fases está en `specs/backlog.md` y se revisa entre fase y fase.
