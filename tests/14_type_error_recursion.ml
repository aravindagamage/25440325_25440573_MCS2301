# A function cannot call itself, so total is undeclared in its own body
# expect ast: (fun total n (if (< n 1) 0 (+ n (call total (- n 1)))) (call total 4))
# expect check: TYPE ERROR: undeclared function 'total'
let fun total(n) = if n < 1 then 0 else n + total(n - 1) in
total(4)
