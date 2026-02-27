# Контрольная работа №1. Технологии разработки серверных приложений (FastAPI)

## Структура проекта

| Файл | Назначение |
|------|------------|
| `app.py` | Задание 1.1 — приложение с JSON на `/` |
| `main.py` | Задания 1.2–1.5, 2.1, 2.2 — основное приложение |
| `models.py` | Pydantic-модели: User, UserWithAge, Feedback |
| `index.html` | Страница для задания 1.2 |

## Как запускать

### Задание 1.1 (только приветственный JSON)
```bash
uvicorn app:app --reload
```

или

```bash
python3 -m uvicorn app:app --reload
```

Откройте http://localhost:8000 — вернётся `{"message": "Добро пожаловать в моё приложение FastAPI!"}`.  
Если в `app.py` переименуете переменную `app` в `application`, запуск: `uvicorn app:application --reload`.

### Основное приложение (все остальные задания)
```bash
uvicorn main:app --reload
```

или

```bash
python3 -m uvicorn main:app --reload
```

Откройте http://localhost:8000 — отобразится HTML-страница.

## Реализованные маршруты

- **GET /** — HTML из `index.html` (1.2)
- **POST /calculate?num1=5&num2=10** — ответ `{"result": 15}` (1.3)
- **GET /users** — JSON с пользователем (name, id) (1.4)
- **POST /user** — тело JSON `{"name": "...", "age": N}`, в ответе добавлено поле `is_adult` (1.5)
- **POST /feedback** — приём отзыва (name, message), сохранение в список, ответ с благодарностью; валидация: name 2–50 символов, message 10–500, запрещены слова «кринж», «рофл», «вайб» (2.1, 2.2)

## Зависимости

Установка: `pip install -r requirements.txt`
