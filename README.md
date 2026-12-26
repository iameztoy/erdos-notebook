[![The Erdős Notebook by Iban Ameztoy](docs/assets/cover.svg)](https://iameztoy.github.io/erdos-notebook/)

**[Open the notebook ↗](https://iameztoy.github.io/erdos-notebook/)** · [Play with consecutive sums](https://iameztoy.github.io/erdos-notebook/#lab) · [Publication journal](https://iameztoy.github.io/erdos-notebook/#journal) · [MathMining profile](https://mathmining.xyz/m/iban-ameztoy/)

**7 verified results across 6 Erdős problems** · [Latest review · 26 Dec 2026](https://iameztoy.github.io/erdos-notebook/#journal)

Explore sums of powers, divisor sums, additive energy, equal-area triangles and consecutive sums. The [online index](https://iameztoy.github.io/erdos-notebook/#results) offers illustrated cards and a compact list. Each entry links to the original question, the research note and the individual review.

## Published results

| Problem | Contribution | Scope | Published | EPAD review |
| --- | --- | --- | --- | --- |
| [#124](https://www.erdosproblems.com/124) | [The last gap in sums of powers of four bases](https://iameztoy.github.io/erdos-notebook/124.html) | Partial result | 26 Dec 2026 | [VERIFIED](https://erdosproblemaday.com/submission/va8fx0) |
| [#1060](https://www.erdosproblems.com/1060) | [When a large prime changes the solution count](https://iameztoy.github.io/erdos-notebook/1060.html) | Partial result | 26 Dec 2026 | [VERIFIED](https://erdosproblemaday.com/submission/9b8rfz) |
| [#1192](https://www.erdosproblems.com/1192) | [Additive energy with prescribed factor sizes](https://iameztoy.github.io/erdos-notebook/1192.html) | Partial result | 26 Dec 2026 | [VERIFIED](https://erdosproblemaday.com/submission/m2c06h) |
| [#1086](https://www.erdosproblems.com/1086) | [Equal-area triangles on twelve points](https://iameztoy.github.io/erdos-notebook/1086.html#twelve) | Exact value | 25 Dec 2026 | [VERIFIED](https://erdosproblemaday.com/submission/0lw120) |
| [#1086](https://www.erdosproblems.com/1086) | [Equal-area triangles on eleven points](https://iameztoy.github.io/erdos-notebook/1086.html) | Exact value | 24 Dec 2026 | [VERIFIED](https://erdosproblemaday.com/submission/pe8poh) |
| [#867](https://www.erdosproblems.com/867) | [A 37-interval construction](https://iameztoy.github.io/erdos-notebook/867.html) | Partial result | 22 Dec 2026 | [VERIFIED](https://erdosproblemaday.com/submission/sw6jhv) |
| [#839](https://www.erdosproblems.com/839) | [An upper bound on reciprocal sums](https://iameztoy.github.io/erdos-notebook/839.html) | Partial result | 21 Dec 2026 | [VERIFIED](https://erdosproblemaday.com/submission/yf4s68) |

For #124, the sharp threshold of 880 applies to 91 minimal four-base sets with positive exponents. The #1060 result describes all solutions after a specific change of target. The #1192 estimate concerns cyclic groups of prime-power order. The two entries for #1086 give exact values for fixed numbers of points. The general growth questions and the infinite additive-basis question remain open.

VERIFIED is the AI review verdict of [Erdős Problem a Day](https://erdosproblemaday.com/) on the specific contribution. Each review counts once. The two reviews for [#1086](https://iameztoy.github.io/erdos-notebook/1086.html) share a single problem page. See also [Erdős Problems](https://www.erdosproblems.com/) and [MathMining](https://mathmining.xyz/).

## Reproduce the finite check for #839

The [integer checker](checks/certificate839.py) reproduces the certificate from the [original proof](https://github.com/dotcsv/ErdosProblems/issues/1). Run it with Python 3.11 from the repository root.

~~~sh
python3 -I -B -O checks/certificate839.py
~~~

Expected output is `OK 18720 68340 0 7672`. This checks the potential inequalities on 18,720 states and 68,340 transitions. The written proof explains the transfer to the reciprocal sum. The [#867 review](https://erdosproblemaday.com/submission/sw6jhv) describes the Lean reconstruction and separate checks for the finite construction.

## Read and build locally

Open [docs/index.html](docs/index.html) in a browser. All figures, scripts and fonts are bundled. The site also works under a GitHub Pages project path.

The [curated entries](records.json) supply the pages, index, dates, [Atom feed](docs/feed.xml) and table above. With Python 3.11 and no external packages, run

~~~sh
python3 build.py
python3 build.py --check
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
~~~

Open [localhost:8000](http://127.0.0.1:8000/). The [figure generator](figures.py) draws Max Marquardt’s two examples for #1086 and tests all 165 and 220 triples respectively. It checks that adding the twelfth point creates 14 new unit-area triangles, taking the count from 60 to 74. This checks attainment. EPAD reviewed the upper bounds for [eleven](https://erdosproblemaday.com/submission/pe8poh) and [twelve](https://erdosproblemaday.com/submission/0lw120) points separately. The torus knot illustrations are independent of the results.

To test the playground with Node.js 20 or newer, run `node checks/playground.cjs`. It compares all 65,536 sets under both rules with a second implementation using prefix sums.
## Credit

Iban Ameztoy initiated and directs this research. OpenAI Codex (GPT-6) developed the mathematical arguments, Lean formalizations, verification programs and exposition. The external reviews used AI. No human peer review or priority is claimed.

Fonts are distributed under their respective SIL Open Font Licenses for [DM Sans](docs/assets/fonts/dm-sans-LICENSE.txt) and [Source Serif 4](docs/assets/fonts/source-serif-4-LICENSE.txt).
