"""Модульные тесты прототипа трекера тренировок."""
from datetime import date
from main import Exercise, Workout


def test_exercise_volume():
    assert Exercise("Жим", 3, 10, 50).volume() == 1500


def test_workout_total_volume():
    w = Workout(date(2026, 12, 6))
    w.add(Exercise("Жим", 3, 10, 50))
    w.add(Exercise("Тяга", 2, 5, 100))
    assert w.total_volume() == 2500


def test_empty_workout():
    assert Workout(date(2026, 12, 6)).total_volume() == 0
