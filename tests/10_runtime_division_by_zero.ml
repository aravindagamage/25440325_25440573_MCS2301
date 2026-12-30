# Type-correct, but fails at run time
# expect ast: (let x 10 (/ x (- x 10)))
# expect check: OK
# expect static: RUNTIME ERROR: division by zero
# expect dynamic: RUNTIME ERROR: division by zero
let x = 10 in
x / (x - 10)
