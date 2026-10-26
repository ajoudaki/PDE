# Active paper initialization interfaces

This is a scoped, read-only integration inventory. The authoritative new source is `docs/08b-trajectory-compression.qmd`, lines 7397–9508, headed “Stable compilation from initialization.” No paper or book file was edited. Line references below are to the inspected paper before integration. Required canonical-notation and rigorous-mathematics skills were read and applied, including the neural-response-memory reference.

The new compiler strengthens setup provenance and arithmetic guarantees. It does not strengthen the approximation rate, query contract, retained-coordinate parameter powers, dense reference, runtime arithmetic model, or Harmonic whole-sphere onset. The old general initialized-jet existence result and four exact-real rollout cost bounds remain valid.

## Scope and source versions

Scientific inputs were the assigned active files `paper/main.tex`, `paper/appendix.tex`, `paper/compact_initialization.tex`, `paper/compact_selected.tex`, `paper/compact_foundations.tex`, `paper/README.md`, `docs/notation.qmd`, the complete new book section, and the minimal pre-existing book interfaces and already corrected book prose needed for correspondence. The selected scope did not include historical manuscript copies, other studies, or external literature. A live-agent metadata lookup returned completion summaries from unrelated agents; those summaries were not used as scientific inputs or checked against their artifacts.

Observed HEAD: `108d315b740d8ac2d5d25947cadc4af7b42ed57f`. The shared index had no staged paths at the metadata check. Inspected SHA-256 values:

| File | SHA-256 |
| --- | --- |
| `docs/08b-trajectory-compression.qmd` | `c47b83939a6eced21e93b0feffb78b4fd191bd3bed03733b49d74b19974c4877` |
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/appendix.tex` | `b98dbb3dca4ea7037de933feea23a66b6f628922705c25072742122895cf868b` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/README.md` | `0104e12d886865c85be6657237cf1b1e2290e489be0304bd4bd0e00c9ddff902` |

## Central claim and its qualifiers

The book proposition at lines 7416–7456 gives the complete public claim. Its main-paper counterpart should have a distinct label, agreed with the proof agent as `cp:initialization-only`, and cite the new proof section `cp:initonly:proof`. Keeping `cp:initialization` for the existing four-row exact-real rollout proposition avoids changing the meaning of its existing proof and experimental references.

A concise suggested statement, with the existing setup and trajectory norm supplying their definitions, is:

```tex
\begin{proposition}[Initialization-only finite-precision compilation]
\label{cp:initialization-only}
Under \Cref{cp:headline}, Taylor and Harmonic admit compilers from
supplied dense initialization, training data, Taylor's declared passive
inputs, and the stated activation, gap and source-domain certificates.
They take no dense physical-time training steps and preserve the
respective query domains, retained-coordinate bounds
\cref{cp:panel-size,cp:harmonic-size}, and complete-trajectory error
$\|f_{\rm model}-f_n\|_{\mathcal X}\le Y/n$, including the fitted limit.
For every separately fixed admissible problem and confidence, setup bit
work and peak setup memory in bits are $n^{2+o(1)}$ for both methods.
The maximum temporary bit length is $O([\log(en)]^3)$ for Taylor and
$O([\log(en)]^3+[\log(en)]^{3d/2+2})$ for Harmonic; each compiled fixed
numerical coefficient needs $O(\log(en))$ bits.
\end{proposition}
```

This statement requires the following adjacent qualification paragraph, or equivalent qualifications inside the proposition:

```tex
Real supplied values and real activation values must be evaluable to
requested absolute accuracy; their actual work, descriptions and peak
scratch are added to these bounds. Fixed evaluators with polynomial
precision cost preserve the stated width order. Setup constants may
depend on all separately fixed problem parameters and confidence.
Taylor retains its polynomial sufficient-width qualification. Harmonic
uses its original whole-sphere event together with the additional
finite-list gate in \eqref{cp:initonly:harmonic-width}, and remains
eventual; no unchanged numerical threshold or polynomial whole-sphere
onset is asserted. The compiled arrays and original supplied data define
an exact-real autonomous ODE. The proposition gives no indefinitely
rounded runtime, fixed-machine-precision performance, raw-GD guarantee,
or near-linear implicit-Gaussian compiler.
```

Important interpretation details supported by the complete new proof:

- The reference retains its original unrounded Gaussian initialization. Rounding creates the selected coefficients, not a replacement dense reference (book 8482 onward, `lem-initonly-assembly`).
- Inputs are supplied-value access with a cost contract, not a finite bit string representation of arbitrary reals. The logarithmic-bit claim excludes original real data and labels (book 9389–9404 and 9486–9495).
- Temporary dense origin coefficients have order `P=n^{o(1)}` and are discarded. Their work and memory are setup costs, not retained-model state (book 7706–7732, 8032–8065, 9420–9484).
- Only the final fixed numerical coefficients receive the logarithmic-bit claim. The subsequent exact-real ODE may create arbitrary real values; even a retained metric inverse is defined by a solve, not claimed to be a logarithmic-bit fixed rational array (book 8942–8944).
- Taylor's finite-bit implementation uses an initial-preactivation table with exact original input pairings, avoiding an unrounded input-rank decision. Harmonic retains all first-map columns and hence a genuine selected first matrix, covering inputs first queried after setup (book 8525–8538 and 9027–9069).
- The canonical residual is `r=f-y`. The old selected construction's positive deficit `c_C` equals `-r_C`; its corrected readout and comparison error sign changes are explicitly reconciled in the new proof (book 8993–9023 and 9245–9251). This is a local correspondence, not a global notation rewrite.
- The original all-time relative-discrepancy conclusion follows from the preserved `Y/n` bound and the existing actual-dense lower event; its denominator and probability convention are unchanged. It need not be reproved in the main proposition.

## Required local edits

| Active location | Current issue | Minimal integration change |
| --- | --- | --- |
| `paper/main.tex:53` | “The guarantees are exact-real statements” is now overly broad if it describes setup too. | Say that the autonomous runtime guarantees are exact-real; optionally append one sentence announcing finite-bit initialization-only compilation. |
| `paper/main.tex:312` | Setup constant convention points only to the old proposition. | Refer to both setup propositions, preserving the distinction from activation/depth-only `C`. |
| `paper/main.tex:419` | The headline offers qualitative origin jets and efficient numerical continuation as the only alternatives. | Retain both and add the separate finite-bit initialization-only compiler. Replace “in either case” with language covering all three routes. |
| `paper/main.tex:447` | Main setup section currently presents only the rollout proposition. | Keep its table intact; insert `cp:initialization-only` and its qualifications as a separate proposition in this section. A heading such as “Constructing the compressed state” can accommodate both without changing the old label. |
| `paper/main.tex:485` | “The original initialization-jet compiler remains an alternative without an efficient work bound” reads as a current limitation of initialization-only computation generally. | Scope this to the general qualitative proposition `cp:jets`, and point to the new stable origin compiler for a quantitative finite-bit alternative. |
| `paper/main.tex:494` | General explanation says setup offers no finite-precision guarantee. | State that coordinate counts alone do not give precision; the old proposition counts real arithmetic, whereas the new proposition bounds initialization-only bit work and precision. Exclude indefinitely rounded time integration. |
| `paper/main.tex:923` | “Practical finite-precision guarantees” is defensible, but can be misread as denying the new theorem. | Narrow to practical or indefinitely rounded runtime integration, explicitly distinguishing finite-bit compilation. |
| `paper/main.tex:930` | Discussion names only qualitative jets and exact-real rollout alternatives. | Add the zero-dense-step supplied-matrix compiler and its bit cost; scope “These are exact-real arithmetic bounds” to the rollout rows. Preserve the fresh-reference versus supplied-matrix distinction. |
| `paper/appendix.tex:15` | Roadmap has no new proof route. | Add the origin-clock, rounded-prefix, rational-selection/transfer proof reference after the existing rollout/sampler route. |
| `paper/appendix.tex:31` | No new module is included. | Include the new proof module immediately after `compact_initialization`, before feature-learning proof. |
| `paper/appendix.tex:37` | Headline assembly names only provenance and efficient rollout execution proofs. | Add the independent execution proof for `cp:initialization-only`; the remaining dense-ratio assembly stays intact. |
| `paper/compact_selected.tex:646` | Source-interface paragraph mentions only qualitative jets and efficient numerical initialization. | Add a reference to the separate stable finite-bit compiler. |
| `paper/compact_selected.tex:664` | The generic `cp:jets` result says no complexity bound is asserted. | Keep that true statement, but make “this general existence argument” explicit and point to `cp:initialization-only` for the specialized quantitative result. Do not claim the generic rectangular-clock proof acquires the new bound. |
| `paper/compact_initialization.tex:1209` | “Finite-precision values, ranks, barrier comparisons ... would need new perturbation results” is globally obsolete. | Say this rollout proof counts real operations; the new compiler supplies the rounded-source/rational-selection perturbation results. Infinite-time rounded runtime remains unproved. Book 7379–7386 already gives matching corrected wording. |
| `paper/README.md:10` | Opening summary reports only the earlier width/rollout update. | Add the new separate finite-bit compiler and preserve all previous scope qualifiers. |
| `paper/README.md:78` | Source inventory omits new proof module. | Add the new module and its limited role. Keep old `compact_initialization.tex` description as rollout/sampler arithmetic proof. |
| `paper/README.md:92` | Singular initialization-proposition convention. | Refer to both setup propositions with all fixed-parameter constants charged. |
| `paper/README.md:115` | Initialization jets are described as having no efficient bound, followed by globally exact-real/no-finite-bit wording. | Separate generic qualitative jets, old exact-real rollout, and new supplied-dense finite-bit origin compilation. Mention zero physical-time steps and exact-real runtime. |
| `paper/README.md:124` | Width qualifications are correct but incomplete for new Harmonic compiler. | Preserve existing statement and add that Harmonic uses the actual growing finite-list gate without a polynomial whole-sphere onset claim. |

The abstract and introduction can emphasize the new capability without a long cost table: “A separate compiler constructs either selected model from supplied initialization with no dense training steps and `n^{2+o(1)}` setup bit work and peak bits, under the stated evaluation contract.” A short reference to the new proposition is preferable to importing its temporary precision exponents into the introduction. This is a visibility improvement rather than a correction to the existing approximation theorem.

## Statements to preserve

1. `paper/main.tex:451–474`: all four supplied/implicit Gaussian rollout table rows, their exact-real operation model, their coupled dense-reference meanings, and their setup exponent formulas.
2. `paper/main.tex:330–344` and `426–442`: polynomial onset belongs only to Legendre and Taylor. The compiler does not strengthen the independent nonlinear-feature-learning theorem.
3. `paper/compact_foundations.tex:8–75`: the eventual whole-sphere source interface remains intact. Its finite-query lists are fixed before initialization; the new growing deterministic list requires the quantitative finite-list theorem explicitly, not a silent substitution in this eventual statement.
4. `paper/compact_selected.tex:653–753`: the generic initialized-jet existence theorem and its proof remain an independent valid result. In particular, its derivative-evaluator language at 727–729 belongs to that old proof; the new compiler evaluates real activation values and differentiates finite activation polynomials.
5. `paper/compact_selected.tex:891–975` and `979–1096`: the original source dimensions, `Y^4` label factor, finite-panel query contract, and old exact-real source construction remain. The rational compiler has its own assembly proof; it does not make old exact-image/initial-Gram identities true after arbitrary rounding.
6. `paper/main.tex:521–527`: the experiments compute full-horizon disposable dense rollouts. Keep their `cp:initialization` reference and add, if useful, that they do not test the new initialization-only compiler or its bit bounds. Do not relabel these runs as origin-series experiments.
7. `paper/README.md:206–211` and `247–252`: preserve the full offline rollout/float64/ordinary-PRNG disclosures and explicit absence of initialization-only experimental validation. No new experiment or practical speedup follows from this integration.

## Harmonic gate and event accounting

The new book proof fixes the actual angular quadrature before initialization, with

\[
N_x=O([\log(en)]^{3(d-1)/2})\quad(d\ge2),\qquad N_x=2\quad(d=1).
\]

It takes `rho=min(delta/2,1/8)` and requires `n >= N_src(m+N_x,rho)` using the existing explicit finite-list source threshold. It separately requests the original whole-sphere event at failure `delta-rho`. Their union bound gives failure at most `delta`; independence is neither asserted nor needed. See book 8236–8288, especially `eq-initonly-harmonic-width` at line 8246. The gate is eventually satisfiable because `N_x` is polylogarithmic at each fixed problem, but it is an additional gate. The finite-node clock is only a computational device, not a new uniform sphere clock or a polynomial whole-sphere source theorem.

The paper proof agent confirmed the corresponding gate label `cp:initonly:harmonic-width`, main result label `cp:initialization-only`, and proof section `cp:initonly:proof`. Before final integration, search the active files for remaining unscoped phrases “without an efficient work bound”, “no finite-bit”, “not a finite-precision guarantee”, and “would need new perturbation results”; their historical or explicitly old-proof uses may remain with clear scope.

This inventory identifies manuscript edits and scope boundaries. It is not a fresh independent proof review or promotion verdict.
