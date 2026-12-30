# MiniLang

MCS2301 Principles of Programming Languages, group assignment.
A hand-written parser, type checker and interpreter for MiniLang.

| | Member 1 | Member 2 |
|---|---|---|
| Name | A P R Fernando | D G S A Gamage |
| Index number | 25440325 | 25440573 |

Video (unlisted YouTube): https://youtu.be/Tvl28rNaN2g

## Variant

d1 = 5, d2 = 3

- **Rule 1:** `^` is left-associative, so `2 ^ 3 ^ 2` = 64.
- **Construct A:** unary minus, `-e`. Tighter than `*` and `/`, looser than `^`.
- **Construct B:** `e1 xor e2`. Between `or` and `and`, left-associative.

## Requirements

Python 3.10 or later. Standard library only, so there is nothing to install or build.

## Commands

Run these from the repository root.

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic

## Files

| File | Contents |
|---|---|
| `minilang.py` | Command-line entry point |
| `variant.txt` | d1 and d2 |
| `grammar.ebnf`, `parse_tree.txt` | Grammar and the three parse trees |
| `attribute_grammar_*.md` | Type rules |
| `operational_semantics_*.md` | Big-step evaluation rules |
| `minilang_kit/lexer.py`, `ast_nodes.py`, `errors.py` | Tokens, AST nodes and error messages |
| `minilang_kit/parser*.py` | Recursive-descent parser |
| `minilang_kit/type*.py` | Type checker |
| `minilang_kit/interpreter.py`, `eval_*.py`, `runtime_values.py` | Interpreter |
| `tests/`, `tests/public/` | Our tests and the five public tests |
| `results.txt` | Actual output of every test |

## Running the tests

All tests at once, which also rewrites `results.txt`:

    python run_tests.py --cmd "python minilang.py"

| Test | What it checks |
|---|---|
| `tests/01_power_sentence.ml` | Test sentence 1: ^ and - are left-associative, * is tighter than - |
| `tests/02_unary_minus_sentence.ml` | Test sentence 2 (construct A): unary minus is looser than ^, tighter than * |
| `tests/03_xor_sentence.ml` | Test sentence 3 (construct B): xor is between or and and |
| `tests/04_parse_error_comparison.ml` | Comparisons are non-associative, so the second < is an error |
| `tests/05_parse_error_exponent.ml` | Unary minus is looser than ^, so a negative exponent needs brackets |
| `tests/06_type_error_argument.ml` | A function argument must be int, not bool |
| `tests/07_type_error_xor.ml` | Construct B needs bool operands, but x is int |
| `tests/08_scope_local_let.ml` | Static vs dynamic: a local let hides base only in dynamic scoping |
| `tests/09_scope_redefined.ml` | Static vs dynamic: strict is redefined after score is defined |
| `tests/10_runtime_division_by_zero.ml` | Type-correct, but fails at run time |
| `tests/11_runtime_negative_exponent.ml` | Type-correct, but a negative exponent is a run-time error |
| `tests/12_division_rounding.ml` | Division rounds toward zero, so -7 / 2 is -3 and not -4 |
| `tests/13_short_circuit.ml` | and skips its right operand when the left one is false |
| `tests/14_type_error_recursion.ml` | A function cannot call itself, so total is undeclared in its own body |
| `tests/public/01_arithmetic.ml` | Precedence of + - * / and a single ^ |
| `tests/public/02_let_if.ml` | let, if, comparison and boolean operators |
| `tests/public/03_scoping.ml` | Static vs dynamic scoping (the example in the assignment brief) |
| `tests/public/04_type_error.ml` | Branches of an if have different types |
| `tests/public/05_parse_error.ml` | Missing 'in' after the let binding |

Each test on its own (the expected output is in the `# expect` lines of the file):

    python minilang.py ast tests/01_power_sentence.ml
    python minilang.py check tests/01_power_sentence.ml
    python minilang.py run tests/01_power_sentence.ml --scope=static
    python minilang.py run tests/01_power_sentence.ml --scope=dynamic
    python minilang.py ast tests/02_unary_minus_sentence.ml
    python minilang.py check tests/02_unary_minus_sentence.ml
    python minilang.py run tests/02_unary_minus_sentence.ml --scope=static
    python minilang.py run tests/02_unary_minus_sentence.ml --scope=dynamic
    python minilang.py ast tests/03_xor_sentence.ml
    python minilang.py check tests/03_xor_sentence.ml
    python minilang.py run tests/03_xor_sentence.ml --scope=static
    python minilang.py run tests/03_xor_sentence.ml --scope=dynamic
    python minilang.py ast tests/04_parse_error_comparison.ml
    python minilang.py ast tests/05_parse_error_exponent.ml
    python minilang.py ast tests/06_type_error_argument.ml
    python minilang.py check tests/06_type_error_argument.ml
    python minilang.py ast tests/07_type_error_xor.ml
    python minilang.py check tests/07_type_error_xor.ml
    python minilang.py ast tests/08_scope_local_let.ml
    python minilang.py check tests/08_scope_local_let.ml
    python minilang.py run tests/08_scope_local_let.ml --scope=static
    python minilang.py run tests/08_scope_local_let.ml --scope=dynamic
    python minilang.py ast tests/09_scope_redefined.ml
    python minilang.py check tests/09_scope_redefined.ml
    python minilang.py run tests/09_scope_redefined.ml --scope=static
    python minilang.py run tests/09_scope_redefined.ml --scope=dynamic
    python minilang.py ast tests/10_runtime_division_by_zero.ml
    python minilang.py check tests/10_runtime_division_by_zero.ml
    python minilang.py run tests/10_runtime_division_by_zero.ml --scope=static
    python minilang.py run tests/10_runtime_division_by_zero.ml --scope=dynamic
    python minilang.py ast tests/11_runtime_negative_exponent.ml
    python minilang.py check tests/11_runtime_negative_exponent.ml
    python minilang.py run tests/11_runtime_negative_exponent.ml --scope=static
    python minilang.py run tests/11_runtime_negative_exponent.ml --scope=dynamic
    python minilang.py ast tests/12_division_rounding.ml
    python minilang.py check tests/12_division_rounding.ml
    python minilang.py run tests/12_division_rounding.ml --scope=static
    python minilang.py run tests/12_division_rounding.ml --scope=dynamic
    python minilang.py ast tests/13_short_circuit.ml
    python minilang.py check tests/13_short_circuit.ml
    python minilang.py run tests/13_short_circuit.ml --scope=static
    python minilang.py run tests/13_short_circuit.ml --scope=dynamic
    python minilang.py ast tests/14_type_error_recursion.ml
    python minilang.py check tests/14_type_error_recursion.ml
    python minilang.py ast tests/public/01_arithmetic.ml
    python minilang.py check tests/public/01_arithmetic.ml
    python minilang.py run tests/public/01_arithmetic.ml --scope=static
    python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic
    python minilang.py ast tests/public/02_let_if.ml
    python minilang.py check tests/public/02_let_if.ml
    python minilang.py run tests/public/02_let_if.ml --scope=static
    python minilang.py run tests/public/02_let_if.ml --scope=dynamic
    python minilang.py ast tests/public/03_scoping.ml
    python minilang.py check tests/public/03_scoping.ml
    python minilang.py run tests/public/03_scoping.ml --scope=static
    python minilang.py run tests/public/03_scoping.ml --scope=dynamic
    python minilang.py ast tests/public/04_type_error.ml
    python minilang.py check tests/public/04_type_error.ml
    python minilang.py ast tests/public/05_parse_error.ml
