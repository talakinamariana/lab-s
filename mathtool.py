import sys
import time

import cli
from calc import arrays, equation, integration, series, sorting, stats

def open_error(path):
    return ValueError(f"файл {path} не открывается")

def read_numbers(path):
    if path:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                lines = handle.readlines()
        except OSError:
            raise open_error(path)
    else:
        lines = sys.stdin.readlines()
    values = []
    for line in lines:
        for word in line.split():
            try:
                values.append(float(word))
            except ValueError:
                raise ValueError(f"{word} не является числом")
    stats.check_values(values)
    return values

def read_keyboard():
    print("Введите числа (пустая строка — конец ввода):", file=sys.stderr)
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "":
            break
        lines.append(line)
    return " ".join(lines)

def read_array(path):
    if path:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except OSError:
            raise open_error(path)
    else:
        text = read_keyboard()
    values = []
    for word in text.replace(",", " ").split():
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом")
    arrays.check_values(values)
    return values

def write_array(values, path):
    line = " ".join(str(x) for x in values) + "\n"
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        raise ValueError(f"файл {path} не удаётся записать")

def output_array(values, path):
    if path:
        write_array(values, path)
        print(f"Записано элементов: {len(values)} в файл {path}")
    else:
        print(" ".join(str(x) for x in values))

def measure(name, operation, parameters):
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result

def read_coefficients():
    result = []
    for name in ("A", "B", "C"):
        text = input(f"Введите {name}: ")
        try:
            result.append(int(text))
        except ValueError:
            raise ValueError("коэффициент не является целым числом")
    return result

def handle_solve(args):
    given = [args.a, args.b, args.c]
    if all(v is None for v in given):
        a, b, c = read_coefficients()
    elif any(v is None for v in given):
        raise ValueError("укажите все три коэффициента либо ни одного")
    else:
        a, b, c = given
    equation.check({"A": a, "B": b, "C": c})
    kind, d, roots = equation.solve(a, b, c)
    print(f"Уравнение {kind}")
    if d is not None:
        print(f"Дискриминант: {d}")
    if len(roots) == 0:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    return 0

def handle_stats(args):
    values = read_numbers(args.input)
    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")
    return 0

def handle_series(args):
    term, formula = series.SERIES[args.func]
    if args.terms is not None:
        series.check_terms(args.terms)
        total = series.sum_by_terms(term, args.terms)
        count = args.terms
    else:
        series.check_eps(args.eps)
        total, count = series.sum_by_eps(term, args.eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.{series.DIGITS}f}")
    return 0

def handle_integrate(args):
    info = integration.FUNCTIONS[args.func]
    integration.check_limits(args.func, args.start, args.end)
    integration.check_steps(args.steps)
    result = integration.integrate_left(
        info["func"], args.start, args.end, args.steps)
    print(info["formula"])
    print(f"Значение интеграла: {result:.4f}")
    return 0

def handle_fill(args):
    arrays.check_count(args.count)
    arrays.check_bounds(args.low, args.high)
    values = arrays.fill(args.count, args.low, args.high, args.seed)
    output_array(values, args.output)
    return 0

def handle_sort(args):
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"
    measure(f"sort ({args.method})", method, [values, descending])
    output_array(values, args.output)
    print("Массив отсортирован.")
    return 0

def handle_search(args):
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(
            f"искомое число по модулю больше {arrays.MAX_SEARCH}")
    values = read_array(args.input)
    arrays.check_sorted(values)
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0

HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
}

def main(argv):
    parser = cli.build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
