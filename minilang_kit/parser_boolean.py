"""Parser part 2: bindings, if and boolean operators (levels 1 to 5).
"""
from .ast_nodes import FunDef, If, Let, Node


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
