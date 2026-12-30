# Static vs dynamic: a local let hides base only in dynamic scoping
# expect ast: (let base 10 (fun gap n (+ (neg n) base) (fun area_gap side (let base (* side side) (call gap base)) (call area_gap 3))))
# expect check: OK
# expect static: 1
# expect dynamic: 0
let base = 10 in
let fun gap(n) = -n + base in
let fun area_gap(side) = let base = side * side in gap(base) in
area_gap(3)
