# Очищений та стандартизований модуль.
import os
import re
import sys
import time
from math import pi
from typing import List, Dict, Any, Optional

# --- КОНСТАНТИ ---
# Використання UPPER_CASE для констант, усунення дублювання імен файлів
DATA_FILE_PATH = "data.txt"
DEFAULT_CONFIG_PATH = "config.ini"

# --- ДОПОМІЖНІ ФУНКЦІЇ ---


def process_numbers(
    x: int, y: int, numbers_list: Optional[List[int]] = None
) -> List[int]:
    """
    Додає x та y до списку та повертає квадрати чисел > 2.
    Виправлено небезпечний mutable default argument `z=[]`
    на `numbers_list: Optional[List[int]] = None`.
    """
    if numbers_list is None:
        numbers_list = []

    numbers_list.append(x)
    numbers_list.append(y)

    # Використання generator expression для стислості та читабельності
    return [i * i for i in numbers_list if i > 2]


def calculate_sum(data: List[int]) -> int:
    # Обчислює суму елементів у списку. Замінює дублікати: calcSum, CalcSUM, helper1, HELPER_1.
    return sum(data)


def parse_config_file(cfg_path: str) -> Optional[Dict[str, str]]:
    """
    Безпечно парсить файл конфігурації у форматі ключ=значення.
    Використовує `with open` та обробляє конкретні винятки.
    """
    config = {}
    try:
        # Безпечна робота з файлом
        with open(cfg_path, "r", encoding="utf-8") as f:
            for line in f:
                parts = [p.strip() for p in line.split("=", 1)]
                if len(parts) == 2:
                    key, value = parts
                    if key:  # Забезпечення, що ключ не порожній
                        config[key] = value
        return config
    except FileNotFoundError:
        print(f"Помилка: Файл конфігурації '{cfg_path}' не знайдено.")
        return None
    except Exception as e:
        # Уникнення 'bare except', обробка інших помилок читання
        print(f"Помилка при читанні конфігурації {cfg_path}: {e}")
        return None


def format_user_data(user: Dict[str, Any]) -> str:

    # Форматує дані користувача. Усунуто зайві пробіли та невідповідності ключів.
    name = user.get("Name", "N/A")
    age = user.get("age", "N/A")
    city = user.get("City", "")

    return f"{name} - age:{age} - city: {city}"


# --- ГОЛОВНА ЛОГІКА ---


def main_logic() -> int:

    # Головна функція програми.

    # 1. Ініціалізація та аргументи
    # Використання тернарного оператора для чистоти
    cfg_path = sys.argv[1] if len(sys.argv) >= 2 else DEFAULT_CONFIG_PATH

    # 2. Обробка списків (усунення дублювання `doThing`)
    # Зверніть увагу, що `process_numbers` тепер незалежні (не ділять один список)
    res_x = process_numbers(1, 2)
    res_y = process_numbers(3, 4)
    res_z = process_numbers(5, 6)

    # Усунення дублювання операцій з великим списком
    A = list(range(1, 11))
    B = list(range(1, 11))
    big_list = A + B + [11, 12, 13, 14, 15]

    # 3. Обчислення суми (усунення 4-кратного дублювання)
    total_sum = calculate_sum(big_list)

    # 4. Обробка файлу даних
    data_raw = ""
    try:
        with open(DATA_FILE_PATH, "r", encoding="utf-8") as f:
            data_raw = f.read()
    except FileNotFoundError:
        data_raw = "1,2, 3 ,4 ,5,6,7 , 8 , 9 , 10"  # Значення за замовчуванням
    except Exception as e:
        print(f"Помилка при читанні даних: {e}")
        data_raw = "1,2, 3 ,4 ,5,6,7 , 8 , 9 , 10"

    # Використання чистого regex для видалення пробілів та парсингу
    P = re.compile(r"\s+")
    # Обробка даних: видалення пробілів, розділення по ',', конвертація в int
    data_list = []
    for q in data_raw.split(","):
        if q.strip():
            try:
                # Очищення від пробілів та конвертація
                data_list.append(int(P.sub("", q)))
            except ValueError:
                print(f"Помилка конвертації значення: '{q}'")
                pass

    # 5. Сортування та логіка конфігурації

    # Використання вбудованої функції `sorted()` замість неефективних циклів сортування
    sorted_data = sorted(data_list)

    # Завантаження конфігурації
    cfg_map = parse_config_file(cfg_path)
    if cfg_map is None:
        print("Використовується конфігурація за замовчуванням.")
        # Константи замість 'магічних рядків'
        cfg_map = {"mode": "default", "retry": "3", "debug": "false"}

    # Отримання 'mode'. Ключ 'debug' виправлено.
    MODE = cfg_map.get("mode", "default").strip()

    # Умова спрощена. Виключено повторення 'or MODE=='x''.
    VALID_MODES = {"x", "y", "z"}
    if MODE in VALID_MODES:
        print(f"MODE: {MODE}")
        print(f"Total Sum: {total_sum}")
        print(f"Data Length: {len(sorted_data)}")
    else:
        print("UNKNOWN MODE")

    # 6. Обробка даних користувачів
    users = [
        {"Name": "Ivan", "age": 30, "City": "Kyiv"},
        {"Name": "Olga", "age": 25},
        {"age": 41, "Name": "Stepan", "City": "Lviv"},
    ]

    # Усунення дублювання логіки форматування
    formatted_results = [format_user_data(u) for u in users]

    # 7. Фінальний вивід (виправлено порушення PEP 8 щодо довжини рядка)
    print("--- Результати ---")
    print(f"Final Sum: {total_sum}")
    print(f"Processed Data: {sorted_data}")
    print(f"Results of process_numbers: x={res_x}, y={res_y}, z={res_z}")
    print("Formatted Users:")
    for res in formatted_results:
        print(f"  > {res}")
    print(f"Current Working Directory: {os.getcwd()}")
    print(f"Current Unix Time: {time.time()}")
    print(f"Pi: {pi}")
    print(f"Config Path: {cfg_path}")
    print(f"Data Path: {DATA_FILE_PATH}")

    # 8. Завершення
    # Умова `if True==True==True` спрощена.
    print("done")
    return 0


if __name__ == "__main__":
    # Виклик головної функції
    sys.exit(main_logic())