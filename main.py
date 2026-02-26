"""
Контрольная работа №1. FastAPI: задания 1.2, 1.3, 1.4, 1.5, 2.1, 2.2.
Запуск: uvicorn main:app --reload
"""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from models import User, UserWithAge, Feedback

app = FastAPI()

# Задание 1.4: экземпляр пользователя
current_user = User(name="Ваше Имя и Фамилия", id=1)

# Задание 2.1, 2.2: хранилище отзывов
feedbacks: list[Feedback] = []


# --- Задание 1.2: GET / возвращает HTML-страницу ---
@app.get("/")
def root():
    html_path = Path(__file__).parent / "index.html"
    return FileResponse(html_path)


# --- Задание 1.3: POST /calculate — сумма двух чисел ---
@app.post("/calculate")
def calculate(num1: int, num2: int):
    return {"result": num1 + num2}


# --- Задание 1.4: GET /users — данные о пользователе ---
@app.get("/users")
def get_users():
    return current_user.model_dump()


# --- Задание 1.5: POST /user — пользователь + is_adult ---
@app.post("/user")
def check_user_adult(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult,
    }


# --- Задание 2.1, 2.2: POST /feedback — приём и сохранение отзывов ---
@app.post("/feedback")
def post_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
