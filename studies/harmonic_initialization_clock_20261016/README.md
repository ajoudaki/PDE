# Harmonic compression from initialization-only arithmetic

## Question and scope

Extend the stable pure-initialization Taylor compiler to Harmonic compression,
without changing its whole-input-sphere, complete-trajectory and endpoint
prediction contract, retained-coordinate parameter powers, or admissible dense
network/activation/data class. Seek polynomial-width setup work with controlled
polylogarithmic working precision and no actual dense training steps. Setup cost,
retained real coordinates, coefficient precision, and autonomous-runtime numerical
integration are distinct claims.

This is a new investigation requested on 2026-10-16. The user explicitly approved
the dependency proofs in `taylor_local_rollout_initialization_20261016` on this
turn. Other allowed sources are the current `paper/`, maintained `docs/` and
`code/`, and this study's own artifacts. No other studies or archived book are
inputs. The paper and book remain unchanged; no commit or training campaign is
requested.

## Work allocation and validity gates

- Coordinator: reconcile current Harmonic statement and all proof inputs;
  integrate the result and organize fresh checks.
- Finite-node clock: explicit growing deterministic quadrature-panel source
  event, clock-jet precision and setup costs. Owns `FINITE_NODE_CLOCK.md`.
- Spatial reconstruction: stable quadrature and harmonic-basis evaluation,
  unchanged whole-sphere approximation. Owns `SPATIAL_RECONSTRUCTION.md`.
- Selected assembly: genuine first-layer matrix for unseen queries, stable
  coordinate selection and full-time perturbation transfer. Owns
  `WHOLE_SPHERE_ASSEMBLY.md`.

Routes initially read only their assigned approved sources, not each other's
drafts. No claim of transfer is presumed. Critical gates: the finite node list
may grow with width; a finite-panel first-layer table cannot replace Harmonic's
unseen-input decoder; source evaluation must preserve the full-sphere theorem;
numerical harmonic and selection work cannot hide an exact-rank or basis oracle.

## Result and checks

Status: internally checked, including fresh isolated complete-chain and
downstream-assembly reviews; not promoted. Start with `RESULT.md` for the
integrated statement, construction, qualifications and setup ledger.

The compiler takes zero dense training steps. It preserves all-time,
whole-sphere error at most `Y/n` and the original Harmonic retained count
`C(m+d)^2+(C/d)^(d+1)(Ym/gamma)^4 log(en)^(3d+2)`.
Its setup bit work and peak bits are `n^(2+o(1))` for separately fixed
problem parameters and confidence, with supplied-data/evaluator costs
charged separately. Source precision is cubic-logarithmic; maximum
compiler temporary precision is dimension-dependent polylogarithmic.
The final fixed retained arrays have logarithmic bits per entry.

The numerical source event is applied at each width to the actual growing
deterministic quadrature list. Its explicit additional width gate preserves
the original eventual Harmonic scope, not an identical numerical threshold
or a newly polynomial whole-sphere onset. The retained first-layer matrix
acts on every sphere input; no fixed test panel replaces that decoder.
The runtime guarantee remains for the exact-real autonomous ODE, not
indefinite fixed-precision numerical integration or practical float64 speed.

Evidence:

- `FINITE_NODE_CLOCK.md`: growing finite-list source gate, passive backward
  sources, zero-step clock recurrence and finite-precision resource ledger.
- `SPATIAL_RECONSTRUCTION.md`: explicit geometry, quadrature, coefficient
  rounding, image pairing and original source-rank powers.
- `WHOLE_SPHERE_ASSEMBLY.md`: rational selector and metric rounding, full
  first-layer decoder, fitting, cancellation and complete-time transfer.
- `AUDIT_COMPLETE.md`: fresh isolated full-chain review, PASS under the
  stated inherited model/source and computational qualifications.
- `AUDIT_ASSEMBLY.md`: separate fresh isolated conditional assembly review,
  PASS; it does not independently certify source generation.
- `python studies/harmonic_initialization_clock_20261016/check_angular_norms.py`:
  PASS, 294 exact rational checks, dimensions 3--8 and degrees 0--6.
  This is an algebraic consistency test, not a training experiment.

No paper/book source was changed, no neural training experiment was run,
and no commit was requested or made. The canonical-notation and rigorous
research/proof workflows kept setup, retained state, finite precision and
runtime integration as distinct claims.

Entry HEAD: `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`; index initially empty.
Existing unrelated dirty files are preserved. Generated scratch, if needed,
belongs to `data/generated/harmonic_initialization_clock_20261016/`.
