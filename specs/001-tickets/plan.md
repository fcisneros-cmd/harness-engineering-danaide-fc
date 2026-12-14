# Plan · 001 Crear y consultar tickets (MDA-1)

## Enfoque

Una API FastAPI con tres endpoints (crear, ver por id, listar con filtros) sobre una tabla `tickets`
en PostgreSQL, todo levantado con Docker Compose. La validación de entrada la hace Pydantic, y los
campos que pone el sistema nunca se leen del pedido. Los tests de pytest pegan contra la API, desde
afuera, con un PostgreSQL real.

## Decisiones por defecto (cambialas si no te cierran)

| ID | Decisión | Por qué | Alternativa descartada | Cubre |
|---|---|---|---|---|
| D1 | `POST /tickets` → 201, `GET /tickets/{id}` → 200, `GET /tickets` → 200 | REST estándar, lo que espera cualquier cliente de una API | Un solo endpoint con acción en el cuerpo | R1, R8, R10 |
| D2 | id UUID4 generado por la API | Único sin coordinar, y no deja adivinar cuántos tickets hay | Entero autoincremental | R2 |
| D3 | Validación con Pydantic; errores → 422 | Estándar de FastAPI, sin validar a mano | 400 armado a mano | R3–R6, R12 |
| D4 | Modelo de entrada sin `id`, `estado`, `nivel` ni `creado_en`; los extras se ignoran | Imposible que el pedido pise datos del sistema | Rechazar con 422 si vienen | R7 |
| D5 | `prioridad` y `estado` como enums de Python, guardados como texto | Legible en la base y fácil de ampliar | Enum nativo de PostgreSQL | R4, R11, R12 |
| D6 | Email validado con `EmailStr` de Pydantic | Ya resuelve el formato | Regex propia | R5 |
| D7 | `creado_en` en UTC, con zona horaria | Los SLA (MDA-4) van a restar fechas | Hora local sin zona | R2, R10 |
| D8 | SQLAlchemy 2 + Alembic para la tabla | Migraciones versionadas para las próximas fases | `create_all` al arrancar | R13 |
| D9 | Tests contra PostgreSQL real en Docker; tabla vacía antes de cada test | Lo pide el stack de la constitución y evita sorpresas de otra base | SQLite en memoria | todos |
| D10 | 404 con `{"detail": "Ticket no encontrado"}` | Respuesta estándar de FastAPI | 200 con cuerpo vacío | R9 |
| D12 | Estados válidos para filtrar: `abierto` y `cerrado` (agregada en T6) | `cerrado` llega con MDA-3; filtrarlo no debe dar error | Solo `abierto` | R12 |
| D11 | Un id sin forma de UUID en `GET /tickets/{id}` → 404 | Para quien consulta, igual no existe | 422 | R9 |

## Lo que el spec no nombra

| Caso | Propuesta | Test | ¿Es del spec? |
|---|---|---|---|
| Dos tickets creados en el mismo instante | Desempate por id; subió al spec (R10) | `test_r10_desempate_mismo_instante` | Resuelto en el spec |
| Prioridad con mayúscula (`"Alta"`) | Se acepta y se guarda en minúscula; subió al spec (R4) | `test_r4_normaliza_mayusculas` | Resuelto en el spec |
| Textos con espacios al principio o al final | Se recortan; subió al spec (R14) | `test_r14_recorta_espacios` | Resuelto en el spec |
| `POST` con `estado: cerrado` o `nivel: 3` | Se ignoran (R7) | `test_r7_ignora_campos_del_sistema` | No: ya lo cubre R7. |
| Id sin forma de UUID | 404 (D11) | `test_r9_id_mal_formado` | No: es decisión de ingeniería. |

## Validación

- Cada R<n> con al menos un test `test_r<n>_...` en `tests/`.
- `docker compose run --rm api pytest` en verde.
- Cobertura ≥ 80 % (`pytest --cov`).
