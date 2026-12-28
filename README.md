# Практичний проєкт №1 — Notes API

Середній рівень: REST API для нотаток, Docker-контейнер, запуск через Bash,
взаємодія локального застосунку з PostgreSQL у контейнері, постійне зберігання.

## Необхідні інструменти
Python 3.10+ (SQLite 3.35+), Docker, Bash, Git. На Windows — WSL2 з Docker Desktop
та увімкненою інтеграцією WSL. На Linux/macOS — звичайний термінал.
Усі команди виконувати в каталозі проєкту. Потрібен доступ до Інтернету для
отримання Docker-образів і залежності psycopg. Пароль БД — лише навчальний.

## 1. Запуск локально (скриншот 1)
Термінал A:
```bash
python3 app.py
```
Термінал B:
```bash
python3 test_api.py
```
Зробити скриншот команд та результату PASS. Зупинити сервер Ctrl+C у терміналі A.

## 2. Застосунок у Docker (скриншот 2)
```bash
bash run.sh api
docker ps
python3 test_api.py
```
Зробити скриншот результатів. Звільнити порт 8000:
```bash
docker rm -f nure-notes-api
```

## 3. Застосунок на хості + PostgreSQL у контейнері (скриншот 3)
Термінал A:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
bash run.sh db
docker ps
docker volume inspect nure-notes-data
export DATABASE_URL="postgresql://notes:notes_lab_password@127.0.0.1:5433/notes"
python3 app.py
```
Термінал B:
```bash
python3 test_api.py
```
Зробити скриншот: health має показати postgresql, а POST/GET — створену нотатку.

## 4. Перевірка Volume (скриншот 4)
Зупинити API Ctrl+C у терміналі A. Виконати там:
```bash
docker rm -f nure-notes-db
bash run.sh db
python3 app.py
```
У терміналі B:
```bash
python3 test_api.py --read-only
```
Очікуваний результат: попередня нотатка з тим самим id, PASS; нової нотатки
не створено. Зробити скриншот видалення/повторного запуску контейнера та GET.
Не видаляйте volume: саме в ньому залишаються дані.

Після перевірки зупинити API (Ctrl+C) і контейнер:
```bash
docker stop nure-notes-db
```

## 5. GitHub та звіт
Створити порожній репозиторій GitHub (не додавати README під час створення).
```bash
git init
git add app.py Dockerfile requirements.txt run.sh test_api.py README.md .gitignore .dockerignore
git commit -m "Complete laboratory work 1"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```
Замінити URL на адресу власного репозиторію. За потреби налаштувати Git identity.
Додати до звіту ПІБ, групу, посилання GitHub і реальні скриншоти.
Експортувати у PDF з назвою ПІБ_група_ЛР_1.pdf та завантажити на DL.
Docker Compose не використовується: це вимога високого рівня.
