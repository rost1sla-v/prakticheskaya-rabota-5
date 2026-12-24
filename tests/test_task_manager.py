"""Простейшие проверки модели задачи."""
import unittest
from src.task_manager import Task

class TaskTests(unittest.TestCase):
    def test_default_status(self):
        task = Task("Проверка")
        self.assertEqual(task.status, "Запланирована")

    def test_custom_status(self):
        task = Task("Проверка", "Готово")
        self.assertEqual(task.status, "Готово")

if __name__ == "__main__":
    unittest.main()
