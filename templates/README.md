[![The Erdős Notebook by Iban Ameztoy](docs/assets/cover.svg)]($site)

**[Open the notebook ↗]($site)** · [Play with consecutive sums](${site}#lab) · [Publication journal](${site}#journal) · [MathMining profile]($profile)

Which integers can be written as sums of powers of four bases? Can two numbers give the same answer when each is multiplied by the sum of its divisors? How many triangles of equal area can eleven or twelve points determine? These notes also explore additive energy in cyclic groups, consecutive sums and the growth of reciprocal sums.

## Published results

| Problem | Contribution | Published | Review |
| --- | --- | --- | --- |
$rows

For #124, the sharp threshold of 880 applies to 91 minimal four-base sets with positive exponents. The #1060 result describes all solutions after a specific change of target. The #1192 estimate concerns cyclic groups of prime-power order. The two entries for #1086 give exact values for fixed numbers of points. The general growth questions and the infinite additive-basis question remain open.

VERIFIED is the assessment of [Erdős Problem a Day](https://erdosproblemaday.com/) on the specific contribution. The notes link to the original questions, previous work, stronger bounds and the review scope. See also [Erdős Problems](https://www.erdosproblems.com/) and [MathMining](https://mathmining.xyz/).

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
