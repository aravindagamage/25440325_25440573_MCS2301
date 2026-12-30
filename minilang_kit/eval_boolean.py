"""Interpreter part 2: bindings, if, comparisons and boolean operators.

Follows operational_semantics_bindings.md, and rule (Fun) in
operational_semantics_functions.md. Includes construct B (xor).
`env` maps each visible name to its value.
"""
from .ast_nodes import BinOp, FunDef, If, Let, Not
from .runtime_values import Function, need_bool, need_int


class BooleanEval:
    def eval_let(self, node: Let, env: dict):
        value = self.eval(node.value, env)
        return self.eval(node.body, {**env, node.name: value})

    def eval_fundef(self, node: FunDef, env: dict):
        """The function remembers env, the environment where it is defined."""
        function = Function(node.param, node.body, env)
        return self.eval(node.rest, {**env, node.name: function})

    def eval_if(self, node: If, env: dict):
        """Only the chosen branch is evaluated."""
        if need_bool(self.eval(node.cond, env), "condition of 'if'"):
            return self.eval(node.then_branch, env)
        return self.eval(node.else_branch, env)

    def eval_not(self, node: Not, env: dict) -> bool:
        return not need_bool(self.eval(node.expr, env), "operand of 'not'")

    def eval_logic(self, node: BinOp, env: dict) -> bool:
        """and / or skip the right operand when the left one decides the
        result. Construct B (xor) always needs both."""
        left = need_bool(self.eval(node.left, env),
                         f"left operand of '{node.op}'")
        if node.op == "and" and not left:
            return False
        if node.op == "or" and left:
            return True
        right = need_bool(self.eval(node.right, env),
                          f"right operand of '{node.op}'")
        return left != right if node.op == "xor" else right

    def eval_comparison(self, node: BinOp, env: dict) -> bool:
        left = need_int(self.eval(node.left, env),
                        f"left operand of '{node.op}'")
        right = need_int(self.eval(node.right, env),
                         f"right operand of '{node.op}'")
        return left < right if node.op == "<" else left == right
