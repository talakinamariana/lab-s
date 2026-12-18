import math

MAX_VALUE = 10_000 

def check(coefficients):
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")
    if coefficients["A"] == 0 and coefficients["B"] == 0:
        raise ValueError("это не уравнение")

def solve(a, b, c):
    if a == 0:
        return "линейное", None, [-c / b]
    d = b * b - 4 * a * c  
    if d > 0:
        root = math.sqrt(d)
        return "квадратное", d, [(-b + root) / (2 * a), (-b - root) / (2 * a)]
    if d == 0:
        return "квадратное", d, [-b / (2 * a)]
    return "квадратное", d, []  