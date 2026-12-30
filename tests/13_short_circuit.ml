# and skips its right operand when the left one is false
# expect ast: (if (and false (== (/ 1 0) 0)) 1 2)
# expect check: OK
# expect static: 2
# expect dynamic: 2
if false and 1 / 0 == 0 then 1 else 2
