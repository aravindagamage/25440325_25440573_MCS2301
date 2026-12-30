"""Interpreter part 1: literals, names, arithmetic and function calls.

Follows operational_semantics_functions.md. Includes construct A (unary
minus). `env` maps each visible name to its value.
"""
from .ast_nodes import BinOp, Bool, Call, Neg, Num, Var
from .errors import RuntimeErrorML
from .runtime_values import Function, need_int


def divide(a: int, b: int) -> int:
    """Integer division rounding toward zero (Python's // rounds down)."""
    if b == 0:
        raise RuntimeErrorML("division by zero")
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def power(a: int, b: int) -> int:
    if b < 0:
        raise RuntimeErrorML(f"negative exponent {b} in '^'")
    return a ** b


class ArithmeticEval:
    def eval_num(self, node: Num, env: dict) -> int:
        return node.value

    def eval_bool(self, node: Bool, env: dict) -> bool:
        return node.value

    def eval_var(self, node: Var, env: dict):
        value = env[node.name]
        if isinstance(value, Function):     # possible only in dynamic scoping
            raise RuntimeErrorML(f"function '{node.name}' used as a value")
        return value

    def eval_neg(self, node: Neg, env: dict) -> int:
        """Construct A."""
        return -need_int(self.eval(node.expr, env), "operand of unary '-'")

    def eval_arithmetic(self, node: BinOp, env: dict) -> int:
        a = need_int(self.eval(node.left, env), f"left operand of '{node.op}'")
        b = need_int(self.eval(node.right, env),
                     f"right operand of '{node.op}'")
        if node.op == "+":
            return a + b
        if node.op == "-":
            return a - b
        if node.op == "*":
            return a * b
        if node.op == "/":
            return divide(a, b)
        return power(a, b)

    def eval_call(self, node: Call, env: dict):
        """The only place where the two scoping modes differ."""
        function = env[node.name]
        if not isinstance(function, Function):  # only in dynamic scoping
            raise RuntimeErrorML(f"'{node.name}' is not a function")
        arg = self.eval(node.arg, env)
        base = function.env if self.scope == "static" else env
        return self.eval(function.body, {**base, function.param: arg})
