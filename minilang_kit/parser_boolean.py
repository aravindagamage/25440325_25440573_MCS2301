"""Parser part 2: bindings, if and boolean operators (levels 1 to 5).

Includes construct B (xor).
Uses parse_add from parser_arithmetic.py for the operands of a comparison.

A left-recursive rule  X = X , op , Y | Y  would make its method call itself
forever, so it is rewritten as  X = Y , { op , Y }  with a while loop. The loop
puts the tree built so far on the left, which keeps it left-associative.
"""
from .ast_nodes import BinOp, FunDef, If, Let, Node, Not


class BooleanRules:
    def parse_expr(self) -> Node:
        """Expr = LetExpr | FunExpr | IfExpr | OrExpr"""
        if self.check("KEYWORD", "let"):
            return self.parse_let_or_fun()
        if self.check("KEYWORD", "if"):
            return self.parse_if()
        return self.parse_or()

    def parse_let_or_fun(self) -> Node:
        """LetExpr = "let" , IDENT , "=" , Expr , "in" , Expr
        FunExpr = "let" , "fun" , IDENT , "(" , IDENT , ")" , "=" , Expr ,
                  "in" , Expr
        Both start with "let", so the token after it decides which one."""
        self.expect("KEYWORD", "let")
        if self.match("KEYWORD", "fun"):
            name = self.expect("IDENT").value
            self.expect("OP", "(")
            param = self.expect("IDENT").value
            self.expect("OP", ")")
            self.expect("OP", "=")
            body = self.parse_expr()
            self.expect("KEYWORD", "in")
            return FunDef(name, param, body, self.parse_expr())
        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        return Let(name, value, self.parse_expr())

    def parse_if(self) -> Node:
        """IfExpr = "if" , Expr , "then" , Expr , "else" , Expr"""
        self.expect("KEYWORD", "if")
        cond = self.parse_expr()
        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()
        self.expect("KEYWORD", "else")
        return If(cond, then_branch, self.parse_expr())

    def parse_or(self) -> Node:
        """OrExpr = XorExpr , { "or" , XorExpr }"""
        left = self.parse_xor()
        while self.match("KEYWORD", "or"):
            left = BinOp("or", left, self.parse_xor())
        return left

    def parse_xor(self) -> Node:
        """XorExpr = AndExpr , { "xor" , AndExpr }   (construct B)"""
        left = self.parse_and()
        while self.match("KEYWORD", "xor"):
            left = BinOp("xor", left, self.parse_and())
        return left

    def parse_and(self) -> Node:
        """AndExpr = NotExpr , { "and" , NotExpr }"""
        left = self.parse_not()
        while self.match("KEYWORD", "and"):
            left = BinOp("and", left, self.parse_not())
        return left

    def parse_not(self) -> Node:
        """NotExpr = "not" , NotExpr | CompExpr"""
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_comparison()

    def parse_comparison(self) -> Node:
        """CompExpr = AddExpr , [ ( "<" | "==" ) , AddExpr ]
        An if, not a while: a second comparison is left unread, so
        a < b < c is a parse error (non-associative)."""
        left = self.parse_add()
        if self.check("OP", "<") or self.check("OP", "=="):
            op = self.advance().value
            return BinOp(op, left, self.parse_add())
        return left
