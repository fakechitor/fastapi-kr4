# FastAPI КР4

## Установка зависимостей

```bash
pip install -r requirements.txt
```

---

## Запуск приложения

```bash
uvicorn app.main:app --reload
```

Swagger UI доступен по адресу: http://127.0.0.1:8000/docs


## Задание 10.1 — Кастомные исключения

Эндпоинты для демонстрации:

```bash
# Вызвать CustomExceptionA (400)
curl http://127.0.0.1:8000/errors/a

# Не вызывать исключение
curl "http://127.0.0.1:8000/errors/a?fail=false"

# Вызвать CustomExceptionB (404) — item не найден
curl http://127.0.0.1:8000/errors/b/999

# Успешный запрос (id 1, 2 или 3)
curl http://127.0.0.1:8000/errors/b/1
```

---

## Задание 10.2 — Валидация данных

```bash
# Валидный пользователь
curl -X POST http://127.0.0.1:8000/validate/user \
  -H "Content-Type: application/json" \
  -d '{"username":"john","age":25,"email":"john@example.com","password":"securepass"}'

# Ошибка: возраст <= 18
curl -X POST http://127.0.0.1:8000/validate/user \
  -H "Content-Type: application/json" \
  -d '{"username":"teen","age":16,"email":"teen@example.com","password":"password1"}'
```

---

## Задания 11.1 и 11.2 — Тесты

### Запуск всех тестов:

```bash
pytest -v
```

### Запуск только sync тестов (11.1):

```bash
pytest tests/test_11_1_users_sync.py -v
```

### Запуск только async тестов (11.2):

```bash
pytest tests/test_11_2_users_async.py -v
```

### Запуск тестов по заданиям:

```bash
pytest tests/test_10_1_errors.py -v       # Задание 10.1
pytest tests/test_10_2_validation.py -v   # Задание 10.2
pytest tests/test_11_1_users_sync.py -v   # Задание 11.1
pytest tests/test_11_2_users_async.py -v  # Задание 11.2
```