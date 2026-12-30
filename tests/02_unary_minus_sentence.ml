# Test sentence 2 (construct A): unary minus is looser than ^, tighter than *
# expect ast: (* (neg (^ 2 2)) 3)
# expect check: OK
# expect static: -12
# expect dynamic: -12
- 2 ^ 2 * 3
