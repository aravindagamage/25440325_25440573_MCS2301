# Attribute grammar, part 2: program, bindings, if and boolean operators

- `E.env` is **inherited**: the types of the names visible in `E`, passed down from the parent.
- `E.type` is **synthesised**: `int`, `bool` or `error`, passed up to the parent.
- `env[x : t]` is `env` with `x` added, hiding any earlier `x`. An operand of type `error` makes the whole expression `error`.

| Production | Semantic rules |
|---|---|
| P → E | E.env = empty<br>P.type = E.type |
| E → let IDENT = E1 in E2 | E1.env = E.env<br>E2.env = E.env[IDENT : E1.type]<br>E.type = E2.type if E1.type is not error, otherwise error |
| E → let fun F ( X ) = E1 in E2 | E1.env = E.env[X : int]<br>E2.env = E.env[F : int → int]<br>E.type = E2.type if E1.type = int, otherwise error |
| E → if E1 then E2 else E3 | E1.env = E2.env = E3.env = E.env<br>E.type = E2.type if E1.type = bool and E2.type = E3.type, otherwise error |
| E → not E1 | E1.env = E.env<br>E.type = bool if E1.type = bool, otherwise error |
| E → E1 bop E2, where bop is or, and, xor (construct B) | E1.env = E.env<br>E2.env = E.env<br>E.type = bool if E1.type = bool and E2.type = bool, otherwise error |
| E → E1 cop E2, where cop is < == | E1.env = E.env<br>E2.env = E.env<br>E.type = bool if E1.type = int and E2.type = int, otherwise error |
