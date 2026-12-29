# A function argument must be int, not bool
# expect ast: (fun double n (* n 2) (call double (< 1 2)))
# expect check: TYPE ERROR: argument of 'double' must be int, but it is bool
let fun double(n) = n * 2 in
double(1 < 2)
