# Construct B needs bool operands, but x is int
# expect ast: (let x 3 (xor (== x 3) x))
# expect check: TYPE ERROR: right operand of 'xor' must be bool, but it is int
let x = 3 in
x == 3 xor x
