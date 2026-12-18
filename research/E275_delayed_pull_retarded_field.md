<a id="e275"></a>
## E275 — "A delayed pull" versus "a field that arrives late": the old kill is sharp and the new form is fine (2026-12-14)

*Standalone entry; block E270–E279 / r275–r284. Thread "Revisit ruled-out ideas for new insights". Revisits E53 (delayed pull) and Shivam's history idea (E120, E204).*

**Question.** E53 killed a pull aimed at where a source used to be: the binary-pulsar orbit would grow, not shrink. Version B builds its fields from retarded propagators (E180, E181). Is a retarded field a delayed pull, and does it die the same way?

**Method (r279).** A circular binary (two equal bodies, opposite charges so the force is attractive; c = 1, radius 1). Compute the orbit-averaged power on one body for (a) a force toward the retarded position of the other body, and (b) the full retarded vector field (Liénard–Wiechert, with the velocity and acceleration terms), for v/c from 0.003 to 0.1, and fit the power law. An instantaneous Newtonian force is the control. The spin-2 quadrupole loss is textbook and was not computed; the vector toy has dipole radiation that gravity lacks.

**Results (computed here).**
- **The naive delayed pull:** P/P₀ = +1.00 (v/c) exactly. A first-order, same-sign gain in orbital energy. At v/c = 10⁻³ (Hulse–Taylor size) it is +1.3×10⁻² per orbit against an observed loss of 4.5×10⁻⁸, about 3×10⁵ times too big and the wrong sign (E53 found a larger factor for the real eccentric orbit).
- **The retarded field:** P/P₀ ∝ (v/c)^2.99, always a loss. No first-order term: the velocity-dependent parts of the retarded field point the force at the source's extrapolated present position. What is left is radiation reaction at third order (fifth for gravity, [established]). The instantaneous control gives zero to 10⁻¹⁸.
- The toy's loss at v/c = 10⁻³ (3.4×10⁻⁸ per orbit) is 0.75 of the observed pulsar loss, which is a coincidence of the toy, not a result (electromagnetism has dipole radiation, gravity does not).

**Plain English.**
- The old kill is real, and it is about one specific thing: a force aimed at the old position. That stays dead.
- A field that takes time to arrive is a different thing, and it is what GR, version B and every wave equation already use. It carries the extra terms that cancel the first-order error, so the orbit loses energy slowly and the right way.
- Shivam's "history of disturbances drives motion" survives only as the field's memory (E120: permanent position shifts, E204) and as the small tail term of the self-force, which is far below any orbit test (not computed here). It is not a force that acts on a body from where something used to be.

**Status:** scaling and sign **computed here** (vector toy); GR's quadrupole **established, not computed**; tail size **order of magnitude only**.

**Files:** [`r279_delayed_pull_retarded_field.py`](r279_delayed_pull_retarded_field.py) (2 s), results [r279](results/r279_delayed_pull_retarded_field.txt), figure ![E275](figures/r279_delayed_pull_retarded_field_overview.png)
