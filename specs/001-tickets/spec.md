# Spec 001 · MDA-1: Crear y consultar tickets

## Objetivo

Que un agente de soporte pueda cargar un ticket en nombre de un cliente y que cualquier agente o
supervisor pueda consultarlo, solo o en un listado filtrado. Es la base de todas las fases
siguientes.

## Alcance

**Entra:**

- Crear un ticket.
- Ver un ticket por su id.
- Listar tickets con filtros opcionales por estado, prioridad y nivel.

**Queda afuera (llega en otras fases o nunca):**

- Modificar o borrar tickets: no hay edición en esta fase y nunca se borran tickets.
- Asignar, responder, escalar y cerrar (MDA-2, MDA-3 y MDA-5).
- Cálculo y marca de vencimientos de SLA (MDA-4 y MDA-6).

## Datos del ticket

| Campo | Quién lo pone | Regla |
|---|---|---|
| `id` | La API | Entero, único, asignado al crear. |
| `cliente_nombre` | El agente | Obligatorio, texto no vacío. |
| `cliente_email` | El agente | Obligatorio, email con formato válido. |
| `categoria` | El agente | Obligatoria, texto libre no vacío. |
| `prioridad` | El agente | Obligatoria: `critica`, `alta`, `media` o `baja`. |
| `descripcion` | El agente | Obligatoria, entre 1 y 2000 caracteres. |
| `estado` | La API | `abierto` al crear. |
| `nivel` | La API | `1` al crear. |
| `creado_en` | La API | Fecha y hora de creación, en UTC. |

## Endpoints

- `POST /tickets`: crea un ticket. Responde `201` con el ticket completo.
- `GET /tickets/{id}`: devuelve el ticket. Responde `404` si no existe.
- `GET /tickets?estado=&prioridad=&nivel=`: lista tickets, del más nuevo al más viejo. Los filtros
  son opcionales y se combinan entre sí.

## Criterios de aceptación

1. **Crear válido:** con todos los campos válidos, `POST /tickets` responde `201` y devuelve el
   ticket con `id`, `estado = abierto`, `nivel = 1` y `creado_en`.
2. **Campos obligatorios:** si falta cualquiera de los campos que pone el agente, la API responde
   `422` y no crea el ticket.
3. **Prioridad inválida:** una prioridad fuera de `critica`, `alta`, `media` o `baja` da `422`.
4. **Email inválido:** un `cliente_email` sin formato de email da `422`.
5. **Descripción:** vacía o de más de 2000 caracteres da `422`; con exactamente 2000 se acepta.
6. **Campos de la API:** si el pedido trae `id`, `estado`, `nivel` o `creado_en`, se ignoran y se
   usan los valores de la API.
7. **Ver por id:** `GET /tickets/{id}` de un ticket creado devuelve `200` con los mismos datos.
8. **No existe:** `GET /tickets/{id}` de un id inexistente da `404`.
9. **Listar:** `GET /tickets` sin filtros devuelve todos los tickets, del más nuevo al más viejo.
10. **Filtrar:** con `estado`, `prioridad` y/o `nivel`, el listado devuelve solo los tickets que
    cumplen todos los filtros dados; sin coincidencias devuelve una lista vacía.
11. **Filtro inválido:** un valor de filtro fuera de los permitidos da `422`.
12. **Persistencia:** los tickets se guardan en PostgreSQL y siguen ahí después de reiniciar la API.

## Supuestos

- Todos los datos de prueba son sintéticos (por ejemplo, `ana.prueba@example.com`).
- Sin login: en esta fase no se registra qué agente creó el ticket.
- El listado no tiene paginación en esta fase; se revisa al llegar a reportes.
