import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(BASE_DIR, "tests.txt")

PY_DISPLAY = "py"

TESTS = []

def add(display_cmd, args, stdin_data=None):
    TESTS.append((display_cmd, args, stdin_data))

# 1–2
add(f"{PY_DISPLAY} mathtool.py stats --input numbers.txt",
    ["stats", "--input", "numbers.txt"])

# 3–6
add(f'"4 1 5" | {PY_DISPLAY} mathtool.py stats', ["stats"], "4 1 5\n")
add(f'"7" | {PY_DISPLAY} mathtool.py stats', ["stats"], "7\n")
add(f'"" | {PY_DISPLAY} mathtool.py stats', ["stats"], "\n")
add(f'"1 2 abc" | {PY_DISPLAY} mathtool.py stats', ["stats"], "1 2 abc\n")

# 7
add(f"{PY_DISPLAY} mathtool.py stats --input nosuch.txt",
    ["stats", "--input", "nosuch.txt"])

# 8–15: series
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 1",
    ["series", "--func", "sqplus", "--terms", "1"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 6",
    ["series", "--func", "sqplus", "--terms", "6"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --eps 0.0001",
    ["series", "--func", "sqplus", "--eps", "0.0001"])
add(f"{PY_DISPLAY} mathtool.py series --func third --eps 0.0001",
    ["series", "--func", "third", "--eps", "0.0001"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 10000",
    ["series", "--func", "sqplus", "--terms", "10000"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 10001",
    ["series", "--func", "sqplus", "--terms", "10001"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --eps 0.001",
    ["series", "--func", "sqplus", "--eps", "0.001"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 6 --eps 0.0001",
    ["series", "--func", "sqplus", "--terms", "6", "--eps", "0.0001"])

# 16–23: integrate
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20 --steps 10",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "1000"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20 --steps 10000",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "10000"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 5 --to 10 --steps 1000",
    ["integrate", "--func", "ratio", "--from", "5", "--to", "10", "--steps", "1000"])
add(f"{PY_DISPLAY} mathtool.py integrate --func root --from -4.9 --to 4.9 --steps 1000",
    ["integrate", "--func", "root", "--from", "-4.9", "--to", "4.9", "--steps", "1000"])
add(f"{PY_DISPLAY} mathtool.py integrate --func root --from -5 --to 5 --steps 100",
    ["integrate", "--func", "root", "--from", "-5", "--to", "5", "--steps", "100"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 4 --to 1 --steps 100",
    ["integrate", "--func", "ratio", "--from", "4", "--to", "1", "--steps", "100"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20 --steps 100001",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "100001"])

# 24–33: solve
add(f"{PY_DISPLAY} mathtool.py solve -a 1 -b -3 -c 2",
    ["solve", "-a", "1", "-b", "-3", "-c", "2"])
add(f"{PY_DISPLAY} mathtool.py solve -c 2 -a 1 -b -3",
    ["solve", "-c", "2", "-a", "1", "-b", "-3"])
add(f"{PY_DISPLAY} mathtool.py solve -a 1 -b -2 -c 1",
    ["solve", "-a", "1", "-b", "-2", "-c", "1"])
add(f"{PY_DISPLAY} mathtool.py solve -a 1 -b 0 -c 5",
    ["solve", "-a", "1", "-b", "0", "-c", "5"])
add(f"{PY_DISPLAY} mathtool.py solve -a 0 -b 2 -c -5",
    ["solve", "-a", "0", "-b", "2", "-c", "-5"])
add(f"{PY_DISPLAY} mathtool.py solve -a 0 -b 0 -c 7",
    ["solve", "-a", "0", "-b", "0", "-c", "7"])
add(f"{PY_DISPLAY} mathtool.py solve -a 50000 -b 1 -c 1",
    ["solve", "-a", "50000", "-b", "1", "-c", "1"])
add(f"{PY_DISPLAY} mathtool.py solve -a abc -b 1 -c 1",
    ["solve", "-a", "abc", "-b", "1", "-c", "1"])
add(f"{PY_DISPLAY} mathtool.py solve -x 1 -b -3 -c 2",
    ["solve", "-x", "1", "-b", "-3", "-c", "2"])
add(f"{PY_DISPLAY} mathtool.py solve", ["solve"], "1\n-3\n2\n")

# 34–35
add(f"{PY_DISPLAY} mathtool.py solve", ["solve"], "1\nx\n2\n")
add(f"{PY_DISPLAY} mathtool.py solve -a 1 -b 2",
    ["solve", "-a", "1", "-b", "2"])

# 36–44
add(f"{PY_DISPLAY} mathtool.py", [])
add(f"{PY_DISPLAY} mathtool.py --help", ["--help"])
add(f"{PY_DISPLAY} mathtool.py series --help", ["series", "--help"])
add(f"{PY_DISPLAY} mathtool.py badcmd", ["badcmd"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 0",
    ["series", "--func", "sqplus", "--terms", "0"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --eps 0",
    ["series", "--func", "sqplus", "--eps", "0"])
add(f"{PY_DISPLAY} mathtool.py series --func third --eps 0.000001",
    ["series", "--func", "third", "--eps", "0.000001"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus",
    ["series", "--func", "sqplus"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20 --steps 0",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "0"])

# --help для каждой команды
add(f"{PY_DISPLAY} mathtool.py solve --help", ["solve", "--help"])
add(f"{PY_DISPLAY} mathtool.py stats --help", ["stats", "--help"])
add(f"{PY_DISPLAY} mathtool.py integrate --help", ["integrate", "--help"])
add(f"{PY_DISPLAY} mathtool.py fill --help", ["fill", "--help"])
add(f"{PY_DISPLAY} mathtool.py sort --help", ["sort", "--help"])
add(f"{PY_DISPLAY} mathtool.py search --help", ["search", "--help"])

# неизвестное имя --func
add(f"{PY_DISPLAY} mathtool.py series --func bad --terms 5",
    ["series", "--func", "bad", "--terms", "5"])
add(f"{PY_DISPLAY} mathtool.py integrate --func bad --from 0 --to 1 --steps 10",
    ["integrate", "--func", "bad", "--from", "0", "--to", "1", "--steps", "10"])

# solve: неизвестный параметр, без значения, лишний параметр, частичные коэффициенты
add(f"{PY_DISPLAY} mathtool.py solve -a", ["solve", "-a"])
add(f"{PY_DISPLAY} mathtool.py solve -a 1 -b 2 -c 3 extra",
    ["solve", "-a", "1", "-b", "2", "-c", "3", "extra"])

# stats: неизвестный / без значения / лишний
add(f"{PY_DISPLAY} mathtool.py stats --bad", ["stats", "--bad"])
add(f"{PY_DISPLAY} mathtool.py stats --input", ["stats", "--input"])
add(f"{PY_DISPLAY} mathtool.py stats extra", ["stats", "extra"])
add(f"{PY_DISPLAY} mathtool.py stats --input numbers.txt extra",
    ["stats", "--input", "numbers.txt", "extra"])

# series: сокращённые имена, неизвестный, без значения, лишний, обязательные
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --te 5",
    ["series", "--func", "sqplus", "--te", "5"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 5 --bad",
    ["series", "--func", "sqplus", "--terms", "5", "--bad"])
add(f"{PY_DISPLAY} mathtool.py series --terms 5",
    ["series", "--terms", "5"])
add(f"{PY_DISPLAY} mathtool.py series --func",
    ["series", "--func"])
add(f"{PY_DISPLAY} mathtool.py series --func sqplus --terms 1 extra",
    ["series", "--func", "sqplus", "--terms", "1", "extra"])

# integrate: совпадающие пределы, за/на границе, nan/inf, шаги 1 и 100000,
# пропуски параметров, сокращения, неизвестный и лишний параметры
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 1 --to 1 --steps 10",
    ["integrate", "--func", "ratio", "--from", "1", "--to", "1", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from -0.1 --to 20 --steps 10",
    ["integrate", "--func", "ratio", "--from", "-0.1", "--to", "20", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20.1 --steps 10",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20.1", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from nan --to 20 --steps 10",
    ["integrate", "--func", "ratio", "--from", "nan", "--to", "20", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to inf --steps 10",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "inf", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from -inf --to 20 --steps 10",
    ["integrate", "--func", "ratio", "--from", "-inf", "--to", "20", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20 --steps 1",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "1"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20 --steps 100000",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "100000"])

add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 20",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "20"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --to 20 --steps 10",
    ["integrate", "--func", "ratio", "--to", "20", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --steps 10",
    ["integrate", "--func", "ratio", "--from", "0", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --from 0 --to 20 --steps 10",
    ["integrate", "--from", "0", "--to", "20", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 1 --steps 10 extra",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "1", "--steps", "10", "extra"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --fr 0 --to 1 --steps 10",
    ["integrate", "--func", "ratio", "--fr", "0", "--to", "1", "--steps", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 1 --ste 10",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "1", "--ste", "10"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from 0 --to 1 --steps 10 --bad",
    ["integrate", "--func", "ratio", "--from", "0", "--to", "1", "--steps", "10", "--bad"])
add(f"{PY_DISPLAY} mathtool.py integrate --func ratio --from",
    ["integrate", "--func", "ratio", "--from"])

# stats: граница диапазона, 20/21, nan/inf через pipe
add(f'"10000" | {PY_DISPLAY} mathtool.py stats', ["stats"], "10000\n")
add(f'"10001" | {PY_DISPLAY} mathtool.py stats', ["stats"], "10001\n")
add(f'"-10001" | {PY_DISPLAY} mathtool.py stats', ["stats"], "-10001\n")
add(f'"nan" | {PY_DISPLAY} mathtool.py stats', ["stats"], "nan\n")
add(f'"inf" | {PY_DISPLAY} mathtool.py stats', ["stats"], "inf\n")
add(f'"-inf" | {PY_DISPLAY} mathtool.py stats', ["stats"], "-inf\n")
add(f'"1 2" | {PY_DISPLAY} mathtool.py stats', ["stats"], "1 2\n")
add(f'20 единиц | {PY_DISPLAY} mathtool.py stats',
    ["stats"], " ".join(["1"] * 20) + "\n")
add(f'21 единица | {PY_DISPLAY} mathtool.py stats',
    ["stats"], " ".join(["1"] * 21) + "\n")


def format_stream(title, text):
    if not text:
        return f"{title} <пусто>\n"
    text = text.replace("\r\n", "\n")
    if not text.endswith("\n"):
        text += "\n"
    return f"{title}\n{text}"


def format_stdin(stdin_data):
    if stdin_data is None or stdin_data == "":
        return "<пусто>"
    return stdin_data.replace("\r\n", "\n").replace("\n", "\\n")


def main():
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"

    blocks = []
    for command, args, stdin_data in TESTS:
        kwargs = {
            "cwd": BASE_DIR,
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
            "text": True,
            "encoding": "utf-8",
            "errors": "replace",
            "env": env,
        }
        if stdin_data is not None:
            kwargs["input"] = stdin_data
        else:
            kwargs["stdin"] = subprocess.DEVNULL

        proc = subprocess.run(
            [sys.executable, "mathtool.py"] + args,
            **kwargs,
        )

        stdout_block = format_stream("stdout:", proc.stdout).rstrip("\n")
        stderr_block = format_stream("stderr:", proc.stderr).rstrip("\n")

        block = "\n".join([
            f"Команда: {command}",
            f"stdin: {format_stdin(stdin_data)}",
            stdout_block,
            stderr_block,
            f"Код возврата: {proc.returncode}",
            "",
        ])
        blocks.append(block)

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(blocks))

    print(f"Готово! Выполнено тестов: {len(TESTS)}")
    print(f"Результат записан в: {OUT_FILE}")


if __name__ == "__main__":
    main()