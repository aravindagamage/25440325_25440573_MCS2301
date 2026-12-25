"""MiniLang command-line entry point.

    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic
    python minilang.py ast FILE
    python minilang.py check FILE
"""
import sys
import threading

from minilang_kit.errors import MiniLangError
from minilang_kit.interpreter import evaluate, format_value
from minilang_kit.parser import parse
from minilang_kit.typechecker import check

# Each nested expression uses several Python calls, so the default limit of
# 1000 calls is too low. The stack must be large enough for the new limit.
MAX_CALLS = 40_000
STACK_BYTES = 128 * 1024 * 1024

USAGE = ("usage: python minilang.py (run FILE --scope=static|dynamic"
         " | ast FILE | check FILE)")


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] not in ("run", "ast", "check"):
        print(USAGE)
        return 2
    command, path = argv[0], argv[1]
    scope = "static"
    for arg in argv[2:]:
        if arg.startswith("--scope="):
            scope = arg.split("=", 1)[1]
    if scope not in ("static", "dynamic"):
        print(USAGE)
        return 2
    try:
        with open(path, encoding="utf-8") as f:
            source = f.read()
    except (OSError, UnicodeDecodeError):
        print(f"error: cannot open '{path}' as a text file")
        return 2
    try:
        tree = parse(source)
        if command == "ast":
            print(tree.sexp())
        elif command == "check":
            check(tree)
            print("OK")
        else:
            check(tree)
            print(format_value(evaluate(tree, {}, scope)))
    except MiniLangError as e:
        print(e)
        return 1
    except RecursionError:
        print("RUNTIME ERROR: the program is nested too deeply")
        return 1
    except NotImplementedError as e:
        print(f"NOT IMPLEMENTED: {e}")
        return 3
    return 0


def start() -> int:
    """Run main in a thread, because only a new thread can get a larger stack."""
    exit_codes = []
    sys.setrecursionlimit(MAX_CALLS)
    threading.stack_size(STACK_BYTES)
    worker = threading.Thread(target=lambda: exit_codes.append(main(sys.argv[1:])))
    worker.start()
    worker.join()
    return exit_codes[0] if exit_codes else 1


if __name__ == "__main__":
    sys.exit(start())
