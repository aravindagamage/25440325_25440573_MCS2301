"""Type checker for MiniLang (Task 3).

Joins the two halves of the attribute grammar. type_of(node, env) passes the
environment down the tree (inherited attribute) and returns the type of the
node (synthesised attribute). Type errors are raised as TypeCheckError.
"""
from .ast_nodes import BinOp, Node
from .type_rules_arithmetic import ArithmeticTypes
from .type_rules_boolean import BooleanTypes


class TypeChecker(ArithmeticTypes, BooleanTypes):
    def type_of(self, node: Node, env: dict[str, str]) -> str:
        """Call the rule for this kind of node, e.g. type_let for Let."""
        if isinstance(node, BinOp):
            if node.op in ("and", "or", "xor"):
                return self.type_logic(node, env)
            if node.op in ("<", "=="):
                return self.type_comparison(node, env)
            return self.type_arithmetic(node, env)
        rule = getattr(self, "type_" + type(node).__name__.lower())
        return rule(node, env)


def check(node: Node) -> str:
    return TypeChecker().type_of(node, {})
