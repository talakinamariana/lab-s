import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(BASE_DIR, "tests.txt")

# Тесты: (отображаемая команда, список аргументов, stdin или None)
TESTS = [
    # 1 и 2 — один запуск stats --input numbers.txt
    ("py mathtool.py stats --input numbers.txt", ["stats", "--input", "numbers.txt"], None),

    # 3–6: stats через конвейер
    ('"4 1 5" | py mathtool.py stats', ["stats"], "4 1 5\n"),
    ('"7" | py mathtool.py stats', ["stats"], "7\n"),
    ('"" | py mathtool.py stats', ["stats"], "\n"),
    ('"1 2 abc" | py mathtool.py stats', ["stats"], "1 2 abc\n"),

    # 7
    ("py mathtool.py stats --input nosuch.txt", ["stats", "--input", "nosuch.txt"], None),

    # 8–15: series
    ("py mathtool.py series --func sqplus --terms 1", ["series", "--func", "sqplus", "--terms", "1"], None),
    ("py mathtool.py series --func sqplus --terms 6", ["series", "--func", "sqplus", "--terms", "6"], None),
    ("py mathtool.py series --func sqplus --eps 0.0001", ["series", "--func", "sqplus", "--eps", "0.0001"], None),
    ("py mathtool.py series --func third --eps 0.0001", ["series", "--func", "third", "--eps", "0.0001"], None),
    ("py mathtool.py series --func sqplus --terms 10000", ["series", "--func", "sqplus", "--terms", "10000"], None),
    ("py mathtool.py series --func sqplus --terms 10001", ["series", "--func", "sqplus", "--terms", "10001"], None),
    ("py mathtool.py series --func sqplus --eps 0.001", ["series", "--func", "sqplus", "--eps", "0.001"], None),
    ("py mathtool.py series --func sqplus --terms 6 --eps 0.0001", ["series", "--func", "sqplus", "--terms", "6", "--eps", "0.0001"], None),

    # 16–23: integrate
    ("py mathtool.py integrate --func ratio --from 0 --to 20 --steps 10", ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "10"], None),
    ("py mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000", ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "1000"], None),
    ("py mathtool.py integrate --func ratio --from 0 --to 20 --steps 10000", ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "10000"], None),
    ("py mathtool.py integrate --func ratio --from 5 --to 10 --steps 1000", ["integrate", "--func", "ratio", "--from", "5", "--to", "10", "--steps", "1000"], None),
    ("py mathtool.py integrate --func root --from -4.9 --to 4.9 --steps 1000", ["integrate", "--func", "root", "--from", "-4.9", "--to", "4.9", "--steps", "1000"], None),
    ("py mathtool.py integrate --func root --from -5 --to 5 --steps 100", ["integrate", "--func", "root", "--from", "-5", "--to", "5", "--steps", "100"], None),
    ("py mathtool.py integrate --func ratio --from 4 --to 1 --steps 100", ["integrate", "--func", "ratio", "--from", "4", "--to", "1", "--steps", "100"], None),
    ("py mathtool.py integrate --func ratio --from 0 --to 20 --steps 100001", ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "100001"], None),

    # 24–33: solve
    ("py mathtool.py solve -a 1 -b -3 -c 2", ["solve", "-a", "1", "-b", "-3", "-c", "2"], None),
    ("py mathtool.py solve -c 2 -a 1 -b -3", ["solve", "-c", "2", "-a", "1", "-b", "-3"], None),
    ("py mathtool.py solve -a 1 -b -2 -c 1", ["solve", "-a", "1", "-b", "-2", "-c", "1"], None),
    ("py mathtool.py solve -a 1 -b 0 -c 5", ["solve", "-a", "1", "-b", "0", "-c", "5"], None),
    ("py mathtool.py solve -a 0 -b 2 -c -5", ["solve", "-a", "0", "-b", "2", "-c", "-5"], None),
    ("py mathtool.py solve -a 0 -b 0 -c 7", ["solve", "-a", "0", "-b", "0", "-c", "7"], None),
    ("py mathtool.py solve -a 50000 -b 1 -c 1", ["solve", "-a", "50000", "-b", "1", "-c", "1"], None),
    ("py mathtool.py solve -a abc -b 1 -c 1", ["solve", "-a", "abc", "-b", "1", "-c", "1"], None),
    ("py mathtool.py solve -x 1 -b -3 -c 2", ["solve", "-x", "1", "-b", "-3", "-c", "2"], None),
    ("py mathtool.py solve", ["solve"], "1\n-3\n2\n"),

    # 34–35
    ("py mathtool.py solve", ["solve"], "1\nx\n2\n"),
    ("py mathtool.py solve -a 1 -b 2", ["solve", "-a", "1", "-b", "2"], None),

    # 36–44
    ("py mathtool.py", [], None),
    ("py mathtool.py --help", ["--help"], None),
    ("py mathtool.py series --help", ["series", "--help"], None),
    ("py mathtool.py badcmd", ["badcmd"], None),
    ("py mathtool.py series --func sqplus --terms 0", ["series", "--func", "sqplus", "--terms", "0"], None),
    ("py mathtool.py series --func sqplus --eps 0", ["series", "--func", "sqplus", "--eps", "0"], None),
    ("py mathtool.py series --func third --eps 0.000001", ["series", "--func", "third", "--eps", "0.000001"], None),
    ("py mathtool.py series --func sqplus", ["series", "--func", "sqplus"], None),
    ("py mathtool.py integrate --func ratio --from 0 --to 20 --steps 0", ["integrate", "--func", "ratio", "--from", "0", "--to", "20", "--steps", "0"], None),

    # Дополнительные проверки из раздела «Что должно быть проверено»
    ("py mathtool.py solve --help", ["solve", "--help"], None),
    ("py mathtool.py stats --help", ["stats", "--help"], None),
    ("py mathtool.py integrate --help", ["integrate", "--help"], None),
    ("py mathtool.py fill --help", ["fill", "--help"], None),
    ("py mathtool.py sort --help", ["sort", "--help"], None),
    ("py mathtool.py search --help", ["search", "--help"], None),

    ("py mathtool.py stats --bad", ["stats", "--bad"], None),
    ("py mathtool.py stats --input", ["stats", "--input"], None),
    ("py mathtool.py stats extra", ["stats", "extra"], None),

    ("py mathtool.py series --func bad --terms 5", ["series", "--func", "bad", "--terms", "5"], None),
    ("py mathtool.py series --func sqplus --te 5", ["series", "--func", "sqplus", "--te", "5"], None),
    ("py mathtool.py series --func sqplus --terms 5 --bad", ["series", "--func", "sqplus", "--terms", "5", "--bad"], None),
    ("py mathtool.py series --terms 5", ["series", "--terms", "5"], None),
    ("py mathtool.py series --func", ["series", "--func"], None),

    ("py mathtool.py integrate --func bad --from 0 --to 1 --steps 10", ["integrate", "--func", "bad", "--from", "0", "--to", "1", "--steps", "10"], None),
    ("py mathtool.py integrate --func ratio --from 1 --to 1 --steps 10", ["integrate", "--func", "ratio", "--from", "1", "--to", "1", "--steps", "10"], None),
    ("py mathtool.py integrate --func ratio --from -0.1 --to 20 --steps 10", ["integrate", "--func", "ratio", "--from", "-0.1", "--to", "20", "--steps", "10"], None),
    ("py mathtool.py integrate --func ratio --from 0 --to 20.1 --steps 10", ["integrate", "--func", "ratio", "--from", "0", "--to", "20.1", "--steps", "10"], None),
    ("py mathtool.py integrate --func ratio --from nan --to 20 --steps 10", ["integrate", "--func", "ratio", "--from", "nan", "--to", "20", "--steps", "10"], None),
    ("py mathtool.py integrate --func ratio --from 0 --to inf --steps 10", ["integrate", "--func", "ratio", "--from", "0", "--to", "inf", "--steps", "10"], None),
    ("py mathtool.py integrate --func ratio --from 0 --to 20", ["integrate", "--func", "ratio", "--from", "0", "--to", "20"], None),

    ('"10001" | py mathtool.py stats', ["stats"], "10001\n"),
    ('"10000" | py mathtool.py stats', ["stats"], "10000\n"),
    ('"nan" | py mathtool.py stats', ["stats"], "nan\n"),
    ('"inf" | py mathtool.py stats', ["stats"], "inf\n"),
    ('"1 2" | py mathtool.py stats', ["stats"], "1 2\n"),
    ('"1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1" | py mathtool.py stats', ["stats"], "1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n"),
    ('"1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1" | py mathtool.py stats', ["stats"], "1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n"),

    ("py mathtool.py solve -a 1", ["solve", "-a", "1"], None),
    ("py mathtool.py solve -a 1 -b 2 -c 3 extra", ["solve", "-a", "1", "-b", "2", "-c", "3", "extra"], None),

    ("py mathtool.py fill -c 1 --bad", ["fill", "-c", "1", "--bad"], None),
    ("py mathtool.py fill -c", ["fill", "-c"], None),
    ("py mathtool.py fill -c 1 extra", ["fill", "-c", "1", "extra"], None),

    ("py mathtool.py sort -m bad", ["sort", "-m", "bad"], None),
    ("py mathtool.py sort -m bubble --bad", ["sort", "-m", "bubble", "--bad"], None),

    ("py mathtool.py search -v 1 --bad", ["search", "-v", "1", "--bad"], None),
    ("py mathtool.py search -v", ["search", "-v"], None),
]


def format_stream(text):
    if not text:
        return "<пусто>"
    text = text.replace("\r\n", "\n")
    if not text.endswith("\n"):
        text += "\n"
    return text


def format_stdin(stdin):
    if stdin is None or stdin == "":
        return "<пусто>"
    return stdin.replace("\r\n", "\n").replace("\n", "\\n")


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

        proc = subprocess.run([sys.executable, "mathtool.py"] + args, **kwargs)

        out = format_stream(proc.stdout)
        err = format_stream(proc.stderr)

        block = (
            f"Команда: {command}\n"
            f"stdin: {format_stdin(stdin_data)}\n"
            f"stdout:\n{out}"
            f"stderr:\n{err}"
            f"Код возврата: {proc.returncode}\n"
        )
        blocks.append(block)

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(blocks))

    print(f"Готово! Выполнено тестов: {len(TESTS)}")
    print(f"Результат записан в: {OUT_FILE}")


if __name__ == "__main__":
    main()