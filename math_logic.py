import math


class Task26:
    def calculator(self, ticket_num):
        # 1. Подготовка переменных
        result = []  # Сюда будем складывать словари {'x': ..., 'y': ...}
        x = 0  # Начальная точка
        end = ticket_num  # Конечная точка (26)
        step = 0.1 * ticket_num  # Шаг (2.6)

        # 2. Цикл while.
        # Пишем +0.0001, чтобы из-за неточности дробей не потерять последнюю точку
        while x <= end + 0.0001:

            # 3. ПРОВЕРКА НА ОДЗ (Область Допустимых Значений)
            # В задании знаменатель (1.2 - x). Если x = 1.2, будет взрыв (деление на 0).
            # Мы проверяем: если x ОЧЕНЬ БЛИЗОК к 1.2, мы эту точку пропускаем.
            if abs(x - 1.2) < 0.001:
                x += step  # ВАЖНО! Перед continue нужно увеличить шаг, иначе вечный цикл!
                continue

            # 4. Вычисление формулы
            # Оборачиваем в try-except на всякий случай
            try:
                numerator = 9.2 * math.cos(x ** 2)  # Числитель
                denominator = x / (1.2 - x)  # Знаменатель
                part2 = abs(math.sin(denominator))
                y = numerator - part2

                # Добавляем в список. Округляем x до 1 знака, y до 4 (как в задании)
                result.append({'x': round(x, 1), 'y': round(y, 4)})
            except ZeroDivisionError:
                pass  # Если вдруг x попал точно в 1.2, просто идем дальше

            # 5. Шагаем дальше
            x += step

        return result

    def find_max(self, table):
        # Если таблица пустая, вернуть нечего
        if not table:
            return None

        # 6. Поиск максимума.
        # Мы берем первую строку как "максимальную" и сравниваем с остальными
        maximum_row = table[0]

        for row in table:
            if row['y'] > maximum_row['y']:
                maximum_row = row

        return maximum_row


# Эта часть нужна, чтобы проверить работу файла, не запуская тесты
# if __name__ == "__main__": означает "выполни это только если запустили ЭТОТ файл"
if __name__ == "__main__":
    tasks = Task26()
    calc_res = tasks.calculator(26)
    print("Таблица:", calc_res)
    print("Максимум:", tasks.find_max(calc_res))