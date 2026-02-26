"""
Задание 1.1: FastAPI-приложение с JSON на корневом URL.
Запуск: uvicorn app:app --reload
(Если переименуете переменную app в application, то: uvicorn app:application --reload)
"""
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}
