# Notes API

Практичний проєкт №1 з дисципліни «DevOps та основи Cloud-застосунків».

Простий REST API для створення та перегляду нотаток.

## Технології

- Python
- SQLite
- PostgreSQL
- Docker
- Bash

## Можливості API

- GET /health — перевірка стану додатку.
- GET /notes — отримання списку нотаток.
- POST /notes — створення нотатки.

## Запуск локально

```bash
python app.py
```

## Запуск у Docker

```bash
bash run.sh api
```

## Запуск PostgreSQL

```bash
bash run.sh db
```

Для збереження даних PostgreSQL використовується Docker Volume.

## Автор

Світличний Т. О., ІТШІ-24-2.
