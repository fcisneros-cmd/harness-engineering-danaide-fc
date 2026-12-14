#!/usr/bin/env bash
# Prueba de humo de MDA-1 (T7, R13): levanta todo desde cero con Docker Compose,
# crea un ticket, reinicia la API y la base, y comprueba que el ticket sigue ahí.
set -euo pipefail

API=http://localhost:8000

esperar_api() {
  for _ in $(seq 1 30); do
    curl -sf "$API/salud" > /dev/null && return 0
    sleep 1
  done
  echo "FALLA: la API no respondió"; exit 1
}

docker compose down -v --remove-orphans > /dev/null 2>&1
docker compose up -d --build > /dev/null 2>&1
esperar_api

creado=$(curl -s -o /tmp/humo_crear.json -w '%{http_code}' -X POST "$API/tickets" \
  -H 'Content-Type: application/json' \
  -d '{"cliente_nombre":"Ana Prueba","cliente_email":"ana.prueba@example.com","categoria":"Facturacion","prioridad":"alta","descripcion":"Prueba de humo"}')
[ "$creado" = "201" ] || { echo "FALLA: crear respondió $creado"; cat /tmp/humo_crear.json; exit 1; }
id=$(sed -E 's/.*"id":"([^"]+)".*/\1/' /tmp/humo_crear.json)

docker compose restart > /dev/null 2>&1
esperar_api

consultado=$(curl -s -o /dev/null -w '%{http_code}' "$API/tickets/$id")
[ "$consultado" = "200" ] || { echo "FALLA: después del reinicio, consultar respondió $consultado"; exit 1; }

echo "OK: el ticket $id sigue después del reinicio (R13)"
