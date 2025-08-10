# Secunda Test Project

Тестовое задание — backend-сервис справочника организаций с поиском по геоданным и видам деятельности.  
Используются: PostgreSQL с расширением PostGIS, FastAPI, Pydantic, SQLAlchemy, Alembic.

---

## Описание

Сервис работает с базой PostGIS, поддерживает миграции и защищён API-ключом. Для запуска применяется Docker Compose.

---

## Требования

- Docker  
- Docker Compose  
- Файл `.env` с переменными окружения (например, DB_NAME, DB_USER, DB_PASS, MODE и др.)  

> Для работы по API-ключу установите `MODE=PROD` в `.env`.

---

## Установка и запуск

```bash
git clone git@github.com:roman-skwortsoff/test_secunda.git
cd test_secunda
chmod +x wait-for-it.sh restore_db.sh
cp .env.example .env
docker compose up
```

#### Для загрузки данных (организаций, зданий) выполните:
```bash
./restore_db.sh
```
