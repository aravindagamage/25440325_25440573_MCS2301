# Test sentence 1: ^ and - are left-associative, * is tighter than -
# expect ast: (- (- (^ (^ 2 3) 2) 4) (* 1 5))
# expect check: OK
2 ^ 3 ^ 2 - 4 - 1 * 5
