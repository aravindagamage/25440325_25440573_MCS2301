# Static vs dynamic: strict is redefined after score is defined
# expect ast: (let strict true (fun score n (if (xor strict (< n 50)) n 0) (let strict false (call score 80))))
# expect check: OK
# expect static: 80
# expect dynamic: 0
let strict = true in
let fun score(n) = if strict xor n < 50 then n else 0 in
let strict = false in
score(80)
