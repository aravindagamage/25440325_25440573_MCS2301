"""Recursive-descent parser for MiniLang (Task 2).

This file holds the token helpers and joins the two halves of the grammar:
parser_boolean.py (levels 1 to 5) and parser_arithmetic.py (levels 6 to 10).
"""
from .ast_nodes import Node
from .errors import ParseError
from .lexer import Token, tokenize
from .parser_arithmetic import ArithmeticRules
from .parser_boolean import BooleanRules

# How token kinds are named in parse errors.
KIND_NAMES = {"IDENT": "identifier", "INT": "integer", "EOF": "end of input"}


class Parser(BooleanRules, ArithmeticRules):
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else KIND_NAMES[kind]
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")          # the whole input must be one expression
        return node


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
