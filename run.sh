#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

case "${1:-api}" in
  api)
    docker build -t nure-notes-api .
    docker rm -f nure-notes-api >/dev/null 2>&1 || true
    docker run -d --name nure-notes-api -p 127.0.0.1:8000:8000 nure-notes-api
    ;;
  db)
    docker volume create nure-notes-data
    docker rm -f nure-notes-db >/dev/null 2>&1 || true
    docker run -d --name nure-notes-db \
      -p 127.0.0.1:5433:5432 \
      -e POSTGRES_USER=notes \
      -e POSTGRES_PASSWORD=notes_lab_password \
      -e POSTGRES_DB=notes \
      -v nure-notes-data:/var/lib/postgresql/data \
      postgres:16
    for attempt in {1..60}; do
      if docker exec nure-notes-db pg_isready -h 127.0.0.1 -U notes -d notes >/dev/null 2>&1; then
        echo "PostgreSQL ready on localhost:5433"
        exit 0
      fi
      sleep 1
    done
    echo "PostgreSQL did not become ready" >&2
    exit 1
    ;;
  *)
    echo "Usage: bash run.sh [api|db]" >&2
    exit 1
    ;;
esac
