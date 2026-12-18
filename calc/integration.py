import math

MAX_STEPS = 100_000  

RATIO_LOW, RATIO_HIGH = 0, 20
ROOT_LOW, ROOT_HIGH = -5, 5

def ratio(x):
    """F(x) = x / (x + 1)."""
    return x / (x + 1)


def root(x):
    """F(x) = sqrt(x^2 + 1)."""
    return math.sqrt(x * x + 1)

FUNCTIONS = {
    "ratio": {
        "func": ratio,
        "formula": "F(x) = x / (x + 1)",
        "low": RATIO_LOW, "high": RATIO_HIGH,
        "low_inclusive": True, "high_inclusive": True,
    },
    "root": {
        "func": root,
        "formula": "F(x) = sqrt(x^2 + 1)",
        "low": ROOT_LOW, "high": ROOT_HIGH,
        "low_inclusive": False, "high_inclusive": False,
    },
}

def in_range(x, info):
    if info["low_inclusive"]:
        above = x >= info["low"]
    else:
        above = x > info["low"]
    if info["high_inclusive"]:
        below = x <= info["high"]
    else:
        below = x < info["high"]
    return above and below


def check_steps(steps):
    if not 1 <= steps <= MAX_STEPS:
        raise ValueError("количество шагов вне диапазона")


def check_limits(name, a, b):
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError("пределы должны быть конечными числами")
    if a >= b:
        raise ValueError("начальный предел не меньше конечного")
    for x in (a, b):
        if not in_range(x, FUNCTIONS[name]):
            raise ValueError("предел вне промежутка")

def integrate_left(func, a, b, steps):
    dx = (b - a) / steps
    result = 0.0
    for i in range(steps):
        x = a + i * dx  
        result = result + func(x) * dx
    return result
