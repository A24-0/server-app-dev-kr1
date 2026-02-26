"""
Pydantic-модели для контрольной работы.
Задание 1.4: User с id, name.
Задание 1.5: User с name, age (для POST /user и is_adult).
Задание 2.1, 2.2: Feedback с валидацией.
"""
from pydantic import BaseModel, Field, field_validator


class User(BaseModel):
    """Задание 1.4: пользователь с id и name."""
    name: str
    id: int


class UserWithAge(BaseModel):
    """Задание 1.5: пользователь для проверки возраста."""
    name: str
    age: int


# Нежелательные слова (в нижнем регистре для проверки)
FORBIDDEN_WORDS = ("кринж", "рофл", "вайб")


class Feedback(BaseModel):
    """Задание 2.1, 2.2: отзыв с валидацией."""
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def no_forbidden_words(cls, v: str) -> str:
        lower = v.lower()
        for word in FORBIDDEN_WORDS:
            if word in lower:
                raise ValueError("Использование недопустимых слов")
        return v
