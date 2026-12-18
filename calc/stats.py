import math

MAX_VALUE = 10_000  
MAX_COUNT = 20      

def check_values(values):
    if len(values) == 0:
        raise ValueError("последовательность пуста")
    if len(values) > MAX_COUNT:
        raise ValueError(f"чисел больше {MAX_COUNT}")
    for v in values:
        if not math.isfinite(v):
            raise ValueError(f"значение {v} не является конечным числом")
        if abs(v) > MAX_VALUE:
            raise ValueError(f"значение {v} по модулю больше {MAX_VALUE}")

def total(values):
    result = 0
    for v in values:
        result = result + v
    return result

def mean(values):
    return total(values) / len(values)

def sum_sq(values):
    result = 0
    for v in values:
        result = result + v ** 2
    return result

def rms(values):
    return math.sqrt(sum_sq(values) / len(values))

def sum_sq_dev(values):
    m = mean(values)  # первый проход: среднее
    result = 0
    for v in values:  # второй проход: отклонения
        result = result + (v - m) ** 2
    return result

def variance(values):
    return sum_sq_dev(values) / len(values)

def std_dev(values):
    return math.sqrt(variance(values))

def sample_std(values):
    if len(values) < 2:
        return None
    return math.sqrt(sum_sq_dev(values) / (len(values) - 1))

def minimum(values):
    result = values[0]  # начинаем с первого элемента, а не с нуля
    for v in values:
        if v < result:
            result = v
    return result

def maximum(values):
    result = values[0]
    for v in values:
        if v > result:
            result = v
    return result

def count_positive(values):
    result = 0
    for v in values:
        if v > 0:
            result = result + 1
    return result

def count_negative(values):
    result = 0
    for v in values:
        if v < 0:
            result = result + 1
    return result

# Таблица вывода: (подпись, функция, формат). Порядок строк = порядок вывода.
REPORT = [
    ("Количество", len, "d"),
    ("Сумма", total, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_sq, ".3f"),
    ("Ср. кв.", rms, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", std_dev, ".3f"),
    ("Станд. откл.", sample_std, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", count_positive, "d"),
    ("Отрицательных", count_negative, "d"),
]
