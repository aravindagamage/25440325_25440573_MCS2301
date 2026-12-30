# Big-step semantics, part 1: functions

`env ⊢ e ⇓ v` means: in environment `env`, expression `e` evaluates to value `v`.
`env[x ↦ v]` is `env` with `x` bound to `v`, hiding any earlier `x`.
A function value `⟨x, body, env⟩` holds the parameter, the body and the environment where the function was defined.

**Function definition**

```
        env[f ↦ ⟨x, e1, env⟩] ⊢ e2 ⇓ v
(Fun) ------------------------------------
       env ⊢ let fun f(x) = e1 in e2 ⇓ v
```

**Application, static scoping:** the body runs in the *defining* environment `env_d`.

```
               env(f) = ⟨x, body, env_d⟩    env ⊢ e ⇓ v1    env_d[x ↦ v1] ⊢ body ⇓ v
(App-Static) -------------------------------------------------------------------------
                                      env ⊢ f(e) ⇓ v
```

**Application, dynamic scoping:** the body runs in the *calling* environment `env`.

```
                env(f) = ⟨x, body, env_d⟩    env ⊢ e ⇓ v1    env[x ↦ v1] ⊢ body ⇓ v
(App-Dynamic) -----------------------------------------------------------------------
                                      env ⊢ f(e) ⇓ v
```

The two application rules differ only in the environment used for the body.
