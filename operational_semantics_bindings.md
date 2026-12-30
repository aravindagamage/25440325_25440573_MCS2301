# Big-step semantics, part 2: let, if and boolean operators

`env ⊢ e ⇓ v` means: in environment `env`, expression `e` evaluates to value `v`.
`env[x ↦ v]` is `env` with `x` bound to `v`, hiding any earlier `x`.

**Let:** `e1` does not see `x`; only `e2` does.

```
       env ⊢ e1 ⇓ v1    env[x ↦ v1] ⊢ e2 ⇓ v
(Let) ---------------------------------------
            env ⊢ let x = e1 in e2 ⇓ v
```

**If:** only one branch is evaluated.

```
           env ⊢ e1 ⇓ true    env ⊢ e2 ⇓ v
(If-True) ----------------------------------
           env ⊢ if e1 then e2 else e3 ⇓ v

            env ⊢ e1 ⇓ false    env ⊢ e3 ⇓ v
(If-False) -----------------------------------
            env ⊢ if e1 then e2 else e3 ⇓ v
```

**And:** the right operand is skipped when the left one is false. `or` is the mirror image.

```
             env ⊢ e1 ⇓ false                   env ⊢ e1 ⇓ true    env ⊢ e2 ⇓ v
(And-False) --------------------------   (And-True) -----------------------------
             env ⊢ e1 and e2 ⇓ false                   env ⊢ e1 and e2 ⇓ v
```

**Xor (construct B):** both operands are always evaluated.

```
       env ⊢ e1 ⇓ v1    env ⊢ e2 ⇓ v2
(Xor) ---------------------------------
       env ⊢ e1 xor e2 ⇓ (v1 ≠ v2)
```
