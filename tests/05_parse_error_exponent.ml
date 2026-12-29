# Unary minus is looser than ^, so a negative exponent needs brackets
# expect ast: PARSE ERROR at 3:5
2 ^ -1
