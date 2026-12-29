"""Parser part 1: arithmetic and primaries (levels 6 to 10 of grammar.ebnf).

Includes construct A (unary minus) and variant rule 1 (left-associative ^).
Uses parse_expr from parser_boolean.py for brackets and call arguments.

A left-recursive rule  X = X , op , Y | Y  would make its method call itself
forever, so it is rewritten as  X = Y , { op , Y }  with a while loop. The loop
puts the tree built so far on the left, which keeps it left-associative.
"""
from .ast_nodes import BinOp, Bool, Call, Neg, Node, Num, Var
from .errors import ParseError


class ArithmeticRules:
    def parse_add(self) -> Node:
        """AddExpr = MulExpr , { ( "+" | "-" ) , MulExpr }"""
        left = self.parse_mul()
        while self.check("OP", "+") or self.check("OP", "-"):
            op = self.advance().value
            left = BinOp(op, left, self.parse_mul())
        return left

    def parse_mul(self) -> Node:
        """MulExpr = UnaryExpr , { ( "*" | "/" ) , UnaryExpr }"""
        left = self.parse_unary()
        while self.check("OP", "*") or self.check("OP", "/"):
            op = self.advance().value
            left = BinOp(op, left, self.parse_unary())
        return left

    def parse_unary(self) -> Node:
        """UnaryExpr = "-" , UnaryExpr | PowExpr   (construct A)"""
        if self.match("OP", "-"):
            return Neg(self.parse_unary())
        return self.parse_pow()

    def parse_pow(self) -> Node:
        """PowExpr = Primary , { "^" , Primary }   (rule 1: left-associative)"""
        left = self.parse_primary()
        while self.match("OP", "^"):
            left = BinOp("^", left, self.parse_primary())
        return left

    def parse_primary(self) -> Node:
        """Primary = INT | "true" | "false" | IDENT
                | IDENT , "(" , Expr , ")" | "(" , Expr , ")" """
        if self.check("INT"):
            return Num(int(self.advance().value))
        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)
        if self.check("IDENT"):
            name = self.advance().value
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)
        if self.match("OP", "("):
            inner = self.parse_expr()
            self.expect("OP", ")")
            return inner
        tok = self.peek()
        raise ParseError(tok.line, tok.col, "expression")
