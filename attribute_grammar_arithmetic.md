# Attribute grammar, part 1: literals, names, calls and arithmetic

- `E.env` is **inherited**: the types of the names visible in `E`, passed down from the parent.
- `E.type` is **synthesised**: `int`, `bool` or `error`, passed up to the parent.
- A function name has type `int → int` in `env`. An operand of type `error` makes the whole expression `error`.

| Production | Semantic rules |
|---|---|
| E → INT | E.type = int |
| E → true, E → false | E.type = bool |
| E → IDENT | E.type = E.env(IDENT) if IDENT is in E.env and is not a function, otherwise error |
| E → IDENT ( E1 ) | E1.env = E.env<br>E.type = int if E.env(IDENT) = int → int and E1.type = int, otherwise error |
| E → ( E1 ) | E1.env = E.env<br>E.type = E1.type |
| E → - E1 (construct A) | E1.env = E.env<br>E.type = int if E1.type = int, otherwise error |
| E → E1 aop E2, where aop is + - * / ^ | E1.env = E.env<br>E2.env = E.env<br>E.type = int if E1.type = int and E2.type = int, otherwise error |
