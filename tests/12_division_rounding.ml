# Division rounds toward zero, so -7 / 2 is -3 and not -4
# expect ast: (/ (neg 7) 2)
# expect check: OK
# expect static: -3
# expect dynamic: -3
-7 / 2
