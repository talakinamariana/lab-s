import argparse

from calc import arrays, integration, series, sorting

def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Решение уравнений, статистика, ряды, интегралы, массивы.",
        allow_abbrev=False,
    )
    sub = parser.add_subparsers(dest="command")

    # solve
    p_solve = sub.add_parser(
        "solve", help="решение уравнения a*x^2 + b*x + c = 0",
        allow_abbrev=False)
    p_solve.add_argument("-a", type=int, help="коэффициент A")
    p_solve.add_argument("-b", type=int, help="коэффициент B")
    p_solve.add_argument("-c", type=int, help="коэффициент C")

    # stats
    p_stats = sub.add_parser(
        "stats", help="показатели последовательности чисел",
        allow_abbrev=False)
    p_stats.add_argument(
        "--input", help="файл с числами (без него — стандартный ввод)")

    # series
    p_series = sub.add_parser(
        "series", help="сумма ряда", allow_abbrev=False)
    p_series.add_argument(
        "--func", required=True, choices=sorted(series.SERIES),
        help="имя ряда")
    group = p_series.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--terms", type=int,
        help=f"сколько слагаемых сложить (1..{series.MAX_TERMS})")
    group.add_argument(
        "--eps", type=float,
        help=f"точность: 0 < eps <= {series.MAX_EPS}")

    # integrate
    p_int = sub.add_parser(
        "integrate", help="численное интегрирование", allow_abbrev=False)
    p_int.add_argument(
        "--func", required=True, choices=sorted(integration.FUNCTIONS),
        help="имя функции")
    p_int.add_argument(
        "--from", dest="start", type=float, required=True,
        help="нижний предел")
    p_int.add_argument(
        "--to", dest="end", type=float, required=True,
        help="верхний предел")
    p_int.add_argument(
        "--steps", type=int, required=True,
        help=f"число прямоугольников (1..{integration.MAX_STEPS})")

    # fill
    p_fill = sub.add_parser(
        "fill", help="создать массив случайных чисел", allow_abbrev=False)
    p_fill.add_argument(
        "-c", "--count", type=int, required=True,
        help=f"количество элементов (1..{arrays.MAX_COUNT})")
    p_fill.add_argument(
        "--min", dest="low", type=int, default=arrays.MIN_VALUE,
        help=f"наименьшее значение (по умолчанию {arrays.MIN_VALUE})")
    p_fill.add_argument(
        "--max", dest="high", type=int, default=arrays.MAX_VALUE,
        help=f"наибольшее значение (по умолчанию {arrays.MAX_VALUE})")
    p_fill.add_argument(
        "--seed", type=int, help="начальное значение генератора")
    p_fill.add_argument(
        "-o", "--output", help="файл для массива (без него — на экран)")

    # sort
    p_sort = sub.add_parser(
        "sort", help="сортировка массива", allow_abbrev=False)
    p_sort.add_argument(
        "-m", "--method", required=True, choices=sorted(sorting.METHODS),
        help="метод сортировки")
    p_sort.add_argument(
        "--order", choices=["asc", "desc"], default="asc",
        help="asc — по возрастанию, desc — по убыванию")
    p_sort.add_argument(
        "-i", "--input", help="файл с массивом (без него — клавиатура)")
    p_sort.add_argument(
        "-o", "--output", help="файл для результата (без него — на экран)")

    # search
    p_search = sub.add_parser(
        "search", help="двоичный поиск числа", allow_abbrev=False)
    p_search.add_argument(
        "-v", "--value", type=int, required=True,
        help=f"искомое число, модуль не больше {arrays.MAX_SEARCH}")
    p_search.add_argument(
        "-i", "--input",
        help="файл с массивом по возрастанию (без него — клавиатура)")

    return parser
