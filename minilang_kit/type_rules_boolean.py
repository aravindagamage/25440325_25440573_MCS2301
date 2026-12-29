"""Type rules part 2: bindings, if, comparisons and boolean operators.

Follows attribute_grammar_boolean.md. Includes construct B (xor).
`env` is the inherited attribute; the returned type is the synthesised one.
"""
from .ast_nodes import BinOp, FunDef, If, Let, Not
from .errors import TypeCheckError
from .type_names import BOOL, FUN, INT, require


class BooleanTypes:
    def type_let(self, node: Let, env: dict[str, str]) -> str:
        """The name is visible only in the body, not in its own value."""
        value_type = self.type_of(node.value, env)
        return self.type_of(node.body, {**env, node.name: value_type})

    def type_fundef(self, node: FunDef, env: dict[str, str]) -> str:
        """Not recursive, so the body does not see the function's own name."""
        body_type = self.type_of(node.body, {**env, node.param: INT})
        require(body_type, INT, f"body of function '{node.name}'")
        return self.type_of(node.rest, {**env, node.name: FUN})

    def type_if(self, node: If, env: dict[str, str]) -> str:
        require(self.type_of(node.cond, env), BOOL, "condition of 'if'")
        then_type = self.type_of(node.then_branch, env)
        else_type = self.type_of(node.else_branch, env)
        if then_type != else_type:
            raise TypeCheckError("branches of 'if' must have the same type, "
                                 f"but they are {then_type} and {else_type}")
        return then_type

    def type_not(self, node: Not, env: dict[str, str]) -> str:
        require(self.type_of(node.expr, env), BOOL, "operand of 'not'")
        return BOOL

    def type_logic(self, node: BinOp, env: dict[str, str]) -> str:
        """and, or, and construct B (xor) : bool x bool -> bool."""
        require(self.type_of(node.left, env), BOOL,
                f"left operand of '{node.op}'")
        require(self.type_of(node.right, env), BOOL,
                f"right operand of '{node.op}'")
        return BOOL

    def type_comparison(self, node: BinOp, env: dict[str, str]) -> str:
        """< and == : int x int -> bool."""
        require(self.type_of(node.left, env), INT,
                f"left operand of '{node.op}'")
        require(self.type_of(node.right, env), INT,
                f"right operand of '{node.op}'")
        return BOOL
