# Tareas · 001 Crear y consultar tickets (MDA-1)

Cada una: test, ver fallar, código, suite verde, commit `MDA-1 Tn: ...`.

| | Tarea | Cubre | Estimado | Depende de | Real |
|---|---|---|---|---|---|
| [x] | **T1** Esqueleto: FastAPI, Docker Compose con PostgreSQL y pytest corriendo | — | ~1 h | — | |
| [x] | **T2** Modelo y tabla `tickets` con migración. **CRÍTICA** | R13 | ~2 h | T1 | |
| [x] | **T3** Crear válido | R1, R2, R7, R14 | ~2 h | T2 | |
| [x] | **T4** Rechazos al crear | R3, R4, R5, R6 | ~1 h | T3 | |
| [x] | **T5** Consultar por id | R8, R9 | ~1 h | T3 | |
| [x] | **T6** Listar y filtrar | R10, R11, R12 | ~2 h | T3 | |
| [x] | **T7** Persistencia tras reinicio y prueba de humo | R13 | ~1 h | T2 | |

**CRÍTICA:** si sale mal, no se sigue.
