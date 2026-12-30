# Type-correct, but a negative exponent is a run-time error
# expect ast: (^ 2 (- 3 5))
# expect check: OK
# expect static: RUNTIME ERROR: negative exponent -2 in '^'
# expect dynamic: RUNTIME ERROR: negative exponent -2 in '^'
2 ^ (3 - 5)
