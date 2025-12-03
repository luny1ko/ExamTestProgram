import unittest
from math_logic import Task26


class TestTask26(unittest.TestCase):

    def setUp(self):
        self.solver = Task26()

    # --- ПОЗИТИВНЫЕ ТЕСТЫ (Проверка нормальной работы) ---

    def test_positive_calculation_start(self):
        """Тест №1 (Позитивный): Проверка расчета в точке x=0"""
        result = self.solver.calculator(26)
        # Находим строку где x=0
        row = next((item for item in result if item['x'] == 0.0), None)

        self.assertIsNotNone(row)
        self.assertAlmostEqual(row['y'], 7.6667, places=4)

    def test_positive_find_max(self):
        """Тест №2 (Позитивный): Поиск максимума в нормальной таблице"""
        fake_table = [
            {'x': 1, 'y': 5.0},
            {'x': 2, 'y': 100.0},
            {'x': 3, 'y': -20.0}
        ]
        maximum = self.solver.find_max(fake_table)
        self.assertEqual(maximum['y'], 100.0)

    # --- НЕГАТИВНЫЕ ТЕСТЫ (Проверка ошибок и исключений) ---

    def test_negative_division_by_zero(self):
        """Тест №3 (Негативный): Проверка точки разрыва x=1.2"""
        # Мы знаем, что при x=1.2 программа должна пропустить точку, а не упасть.
        # Запустим расчет для маленького билета, чтобы быстро дойти до 1.2
        # Пусть ticket=2, тогда шаг 0.2. Точки: 0, 0.2 ... 1.0, 1.2, 1.4

        result = self.solver.calculator(2)

        # Проверяем, что в результатах НЕТ точки x=1.2
        # (Если она есть, значит программа попыталась поделить на ноль или посчитала ерунду)
        bad_point = next((item for item in result if abs(item['x'] - 1.2) < 0.001), None)

        self.assertIsNone(bad_point, "Точка x=1.2 должна быть пропущена!")

    def test_negative_empty_search(self):
        """Тест №4 (Негативный): Поиск максимума в пустой таблице"""
        # Подаем пустой список. Программа не должна крашнуться.
        result = self.solver.find_max([])

        # Ожидаем, что вернется None (или сообщение об ошибке, как у тебя в логике)
        self.assertIsNone(result)


if __name__ == '__main__':
    unittest.main()