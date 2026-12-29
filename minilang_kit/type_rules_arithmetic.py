"""Type rules part 1: literals, names, calls and arithmetic.

Follows attribute_grammar_arithmetic.md. Includes construct A (unary minus).
`env` is the inherited attribute; the returned type is the synthesised one.
"""
from .ast_nodes import BinOp, Bool, Call, Neg, Num, Var
from .errors import TypeCheckError
from .type_names import BOOL, FUN, INT, require


class ArithmeticTypes:
    def type_num(self, node: Num, env: dict[str, str]) -> str:
        return INT

    def type_bool(self, node: Bool, env: dict[str, str]) -> str:
        return BOOL

    def type_var(self, node: Var, env: dict[str, str]) -> str:
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        if env[node.name] == FUN:
            raise TypeCheckError(f"function '{node.name}' must be called "
                                 "with an argument")
        return env[node.name]

    def type_call(self, node: Call, env: dict[str, str]) -> str:
        if node.name not in env:
            raise TypeCheckError(f"undeclared function '{node.name}'")
        if env[node.name] != FUN:
            raise TypeCheckError(f"'{node.name}' is not a function")
        require(self.type_of(node.arg, env), INT,
                f"argument of '{node.name}'")
        return INT

    def type_neg(self, node: Neg, env: dict[str, str]) -> str:
        """Construct A: int -> int."""
        require(self.type_of(node.expr, env), INT, "operand of unary '-'")
        return INT

    def type_arithmetic(self, node: BinOp, env: dict[str, str]) -> str:
        """+ - * / ^ : int x int -> int."""
        require(self.type_of(node.left, env), INT,
                f"left operand of '{node.op}'")
        require(self.type_of(node.right, env), INT,
                f"right operand of '{node.op}'")
        return INT
