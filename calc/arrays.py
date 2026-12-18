import random

MIN_VALUE = -100       
MAX_VALUE = 100        
MAX_COUNT = 1_000_000  
MAX_SEARCH = 1000     

def check_count(count):
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")

def check_bounds(low, high):
    if low < MIN_VALUE or high > MAX_VALUE or low > high:
        raise ValueError(
            f"границы должны лежать в диапазоне {MIN_VALUE}..{MAX_VALUE}, "
            "причём min не больше max")

def check_values(values):
    check_count(len(values))
    for v in values:
        if not MIN_VALUE <= v <= MAX_VALUE:
            raise ValueError(
                f"значение {v} вне диапазона {MIN_VALUE}..{MAX_VALUE}")

def check_sorted(values):
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")

def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values

def binary_search(values, target):
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None
