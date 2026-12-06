"""Прототип трекера тренировок."""
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Exercise:
    name: str
    sets: int
    reps: int
    weight: float = 0.0

    def volume(self) -> float:
        return self.sets * self.reps * self.weight


@dataclass
class Workout:
    day: date
    exercises: list = field(default_factory=list)

    def add(self, exercise: Exercise) -> None:
        self.exercises.append(exercise)

    def total_volume(self) -> float:
        return sum(e.volume() for e in self.exercises)


if __name__ == "__main__":
    w = Workout(date.today())
    w.add(Exercise("Жим лёжа", 3, 10, 60))
    w.add(Exercise("Приседания", 4, 8, 80))
    print(f"Тоннаж тренировки: {w.total_volume()} кг")
