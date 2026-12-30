"""Interpreter for MiniLang (Task 4).

Joins the two halves of the evaluator. eval(node, env) implements the
big-step judgement  env |- node => value. scope is 'static' or 'dynamic'.
"""
from .ast_nodes import BinOp, Node
from .errors import RuntimeErrorML
from .eval_arithmetic import ArithmeticEval
from .eval_boolean import BooleanEval


class Interpreter(ArithmeticEval, BooleanEval):
    def __init__(self, scope: str):
        self.scope = scope

    def eval(self, node: Node, env: dict):
        """Call the rule for this kind of node, e.g. eval_let for Let."""
        if isinstance(node, BinOp):
            if node.op in ("and", "or", "xor"):
                return self.eval_logic(node, env)
            if node.op in ("<", "=="):
                return self.eval_comparison(node, env)
            return self.eval_arithmetic(node, env)
        rule = getattr(self, "eval_" + type(node).__name__.lower())
        return rule(node, env)


def evaluate(node: Node, env: dict, scope: str):
    try:
        return Interpreter(scope).eval(node, env)
    except RecursionError:
        # Under dynamic scoping a function can find itself by name and loop.
        raise RuntimeErrorML("too many nested calls") from None


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
