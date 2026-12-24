"""Минимальный консольный менеджер задач для учебного проекта."""
from dataclasses import dataclass

@dataclass
class Task:
    title: str
    status: str = "Запланирована"


def show_tasks(tasks: list[Task]) -> None:
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. [{task.status}] {task.title}")


def main() -> None:
    tasks = [
        Task("Изучить требования проекта"),
        Task("Подготовить структуру репозитория", "В работе"),
        Task("Проверить результат", "Готово"),
    ]
    print("Учебный менеджер задач")
    show_tasks(tasks)


if __name__ == "__main__":
    main()
