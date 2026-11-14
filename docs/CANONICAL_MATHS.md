# The maths behind the sounds — a reference for players

UniversalSynth is a pet project: a wavetable synthesizer, a piano roll and a library of sounds and loops (LMMS / FL-Studio style) built on the mathematics of Ĥ_RB. **It makes no scientific claims.** This page says what each piece of maths is, so a musician can use it as a sound source and know which statements are solid and which are the author's way of seeing. Everything here is the Ainulindalë repository's canonical maths ([wiki 133](../../Ainulindale/wiki/133_canonical_maths.md)) restated for this project; where the two differ, wiki 133 wins. The code in this repository is not changed by this page.

**Tags.** `ESTABLISHED` = textbook or exactly checked arithmetic (a listing below runs it). `INTERPRETATION` = a way of hearing the maths, not a result. `OPEN` = not settled; do not rely on it.

## 1. Names you will see (and the letters that collide)

| Write | Means | Tag |
|---|---|---|
| Ω_ζΣ | W(1) = 0.5671432904…, the number with x = e^(−x) (the "omega constant") | `ESTABLISHED` |
| d*, d*_RG, d*_taut, d*_ln10 | the four faces of one constant: d* = 0.24631 (the Boundary), the RG value (dimension 8; numeric `OPEN`), Ω_ζΣ/ln 10 (the Flow), d*·ln 10 = Ω_ζΣ (the Translator). Always subscripted. 0.24600 is a measured value and is not one of the four | `ESTABLISHED` for the arithmetic |
| α_fs, A_fermat, α_NN | three **different** things: the fine-structure constant 1/137.036; the Fermat-side "chasing inertia" constant of the horizon work (numeric value `OPEN`); the neural-network Lagrangian's coupling. Never write a bare α | `OPEN` for A_fermat |
| σ_ζ, σ-strata, σ_RB | the real part of s (critical line σ = ½); the sedenion's nested levels σ₀…σ₄; a tilt vector. Never a bare σ | — |
| Ĥ_RB | the RedBlue operator (the mathematics' name). **0_RB / ∅_RB** is the same object in the Monad's notation (the Null Operator, the identity e₀, the point where everything starts empty) | notation |
| J_red, J_blue, J_green | the two currents and their combination: **J_red + J_blue = J_green = 0_RB − 0_BR**. 0_BR is the conjugate, the **return trip** (−Ĥ_BR). The minus sign is how an addition equals a subtraction. The return trip has been tested elsewhere and **still has to be built in code** here | `ESTABLISHED` for the grading (§3.4); the code `OPEN` |

## 2. The Two Trees, in musical terms

- **Telperion = the primes.** It began as the Riemann zeta-zero lattice tree (now the `AbrikosovTree` repository) and runs from the real-number leaves back towards the root. It is **not** the zero-divisor tree (that is a different zero-lattice tree). The primes are the islands that factorisation cannot touch; the zeta zeros flow around them.
- **Laurelin = the factors** (the Fermat side). Its "hole" has the same shape as Telperion: prime and composite together cover every positive integer, with 0 and 1 as the Mingling.
- What you can *hear* of this is §3.1 (zero partials) and §3.3 (prime tones). The assignments of the names to the two octonion halves differ between older files and are an open labelling question (wiki 135, X-20); treat the naming above as the author's current statement.

## 3. Sound recipes (each is a short program that runs as written)

### 3.1 Zeta-zero partials — an inharmonic additive voice  `ESTABLISHED` (the numbers), `INTERPRETATION` (as an instrument)

The imaginary parts γₙ of the non-trivial zeros of ζ(s) can be used as partial frequencies, with amplitude 1/|ρ| (ρ = ½ + iγ), the weight each zero has in the explicit formula for the primes. The partials are not harmonic: the first eight sit at ratios 1, 1.487, 1.770, 2.153, 2.330, 2.659, 2.895, 3.065. The spacing is evenly spread (the zeros repel each other), which gives a bell-like, non-repeating colour. There is **no wavetable cycle**: the sum never repeats, so render it as an additive voice, or as a long one-shot sample.

**Listing 1 — the first eight zero partials** (needs mpmath; runs cold)

```python
import mpmath as mp
mp.mp.dps = 15
f0 = 110.0                                    # pitch of the first partial, Hz
zeros = [float(mp.zetazero(n).imag) for n in range(1, 9)]
amp = [1 / abs(complex(0.5, g)) for g in zeros]     # |1/rho|, rho = 1/2 + i*gamma
for n, (g, a) in enumerate(zip(zeros, amp), 1):
    print('partial %d: gamma = %9.6f  ratio to partial 1 = %.4f  frequency = %7.2f Hz  amplitude (1st = 1) = %.3f' % (n, g, g / zeros[0], f0 * g / zeros[0], a / amp[0]))
```

```
partial 1: gamma = 14.134725  ratio to partial 1 = 1.0000  frequency =  110.00 Hz  amplitude (1st = 1) = 1.000
partial 2: gamma = 21.022040  ratio to partial 1 = 1.4873  frequency =  163.60 Hz  amplitude (1st = 1) = 0.673
partial 3: gamma = 25.010858  ratio to partial 1 = 1.7695  frequency =  194.64 Hz  amplitude (1st = 1) = 0.565
partial 4: gamma = 30.424876  ratio to partial 1 = 2.1525  frequency =  236.77 Hz  amplitude (1st = 1) = 0.465
partial 5: gamma = 32.935062  ratio to partial 1 = 2.3301  frequency =  256.31 Hz  amplitude (1st = 1) = 0.429
partial 6: gamma = 37.586178  ratio to partial 1 = 2.6591  frequency =  292.51 Hz  amplitude (1st = 1) = 0.376
partial 7: gamma = 40.918719  ratio to partial 1 = 2.8949  frequency =  318.44 Hz  amplitude (1st = 1) = 0.346
partial 8: gamma = 43.327073  ratio to partial 1 = 3.0653  frequency =  337.18 Hz  amplitude (1st = 1) = 0.326
```

### 3.2 Schumann cavity tones — an earth-hum drone  `ESTABLISHED`

The Earth–ionosphere cavity resonates at f_n = c/(2πR)·√(n(n+1)). The ideal formula gives 10.59 Hz for the first mode; the measured fundamental is about 7.83 Hz because the real cavity is damped. Decide which you want in the sound bank and label it.

**Listing 2 — Schumann modes** (python3 standard library; runs cold)

```python
import math
c, R = 299792458.0, 6371e3
for n in range(1, 8):
    print('Schumann mode n = %d: ideal lossless cavity %.2f Hz' % (n, c / (2 * math.pi * R) * math.sqrt(n * (n + 1))))
print('measured fundamental: about 7.83 Hz (the ideal value is higher because the real cavity is damped)')
```

```
Schumann mode n = 1: ideal lossless cavity 10.59 Hz
Schumann mode n = 2: ideal lossless cavity 18.34 Hz
Schumann mode n = 3: ideal lossless cavity 25.94 Hz
Schumann mode n = 4: ideal lossless cavity 33.49 Hz
Schumann mode n = 5: ideal lossless cavity 41.02 Hz
Schumann mode n = 6: ideal lossless cavity 48.54 Hz
Schumann mode n = 7: ideal lossless cavity 56.04 Hz
measured fundamental: about 7.83 Hz (the ideal value is higher because the real cavity is damped)
```

### 3.3 Prime tones — one pitch per prime  `ESTABLISHED` (arithmetic), `INTERPRETATION` (the mapping)

Each prime p contributes a circle that turns at rate ln p per unit of t (the Euler factor on the critical line). Reading those rates as pitches, with prime 2 as the root, gives pitch ratios ln p / ln 2, which you can fold into one octave. This is a tuning, not a theorem about music: the folded values are 0, 797, 258, 587, 949, 1065, 37 and 104 cents for p = 2, 3, 5, 7, 11, 13, 17, 19.

**Listing 3 — prime tones, folded into an octave** (python3 standard library; runs cold)

```python
import math
primes = [2, 3, 5, 7, 11, 13, 17, 19]
for p in primes:
    r = math.log(p) / math.log(2)                  # the Euler-factor circle of prime p turns at rate ln p per unit t
    folded = r / 2 ** math.floor(math.log2(r))     # fold into one octave
    print('p = %2d  rate ln p = %.4f  ratio to ln 2 = %.4f  folded into an octave = %.4f  = %7.1f cents' % (p, math.log(p), r, folded, 1200 * math.log2(folded)))
```

```
p =  2  rate ln p = 0.6931  ratio to ln 2 = 1.0000  folded into an octave = 1.0000  =     0.0 cents
p =  3  rate ln p = 1.0986  ratio to ln 2 = 1.5850  folded into an octave = 1.5850  =   797.3 cents
p =  5  rate ln p = 1.6094  ratio to ln 2 = 2.3219  folded into an octave = 1.1610  =   258.4 cents
p =  7  rate ln p = 1.9459  ratio to ln 2 = 2.8074  folded into an octave = 1.4037  =   587.1 cents
p = 11  rate ln p = 2.3979  ratio to ln 2 = 3.4594  folded into an octave = 1.7297  =   948.6 cents
p = 13  rate ln p = 2.5649  ratio to ln 2 = 3.7004  folded into an octave = 1.8502  =  1065.2 cents
p = 17  rate ln p = 2.8332  ratio to ln 2 = 4.0875  folded into an octave = 1.0219  =    37.4 cents
p = 19  rate ln p = 2.9444  ratio to ln 2 = 4.2479  folded into an octave = 1.0620  =   104.1 cents
```

### 3.4 The sixteen voices, the two hands and the two colours  `ESTABLISHED`

Two different splits of the sixteen sedenion dimensions are in use, and they are **not the same**:

- **The hands** (the piano roll's left and right): e₀–e₇ and e₈–e₁₅, the two halves of the Cayley–Dickson doubling (the octonion subalgebra and its complement).
- **The colours** (Red and Blue): J_red is the indices whose bit "4" is clear, {0, 1, 2, 3, 8, 9, 10, 11}, and J_blue the rest, {4, 5, 6, 7, 12, 13, 14, 15}. Red × red is red, red × blue is blue, blue × blue is red. They agree on only four of the eight indices of a hand, so **a hand is not a colour**: the earlier table that coloured the left hand Blue and the right hand Red was a placeholder and is withdrawn.

**Listing 6 — the two splits** (python3 standard library; runs cold)

```python
red = [i for i in range(16) if bin(4 & i).count('1') % 2 == 0]
blue = [i for i in range(16) if i not in red]
print('J_red  indices:', red); print('J_blue indices:', blue)
print('lower half e0-e7:', list(range(8)), '; upper half e8-e15:', list(range(8, 16)))
print('red.red in red, red.blue in blue, blue.blue in red:', all((a ^ b) in red for a in red for b in red), all((a ^ b) in blue for a in red for b in blue), all((a ^ b) in red for a in blue for b in blue))
print('the two splits agree on how many indices:', len(set(red) & set(range(8))), 'of 8 (so they are different splits)')
```

```
J_red  indices: [0, 1, 2, 3, 8, 9, 10, 11]
J_blue indices: [4, 5, 6, 7, 12, 13, 14, 15]
lower half e0-e7: [0, 1, 2, 3, 4, 5, 6, 7] ; upper half e8-e15: [8, 9, 10, 11, 12, 13, 14, 15]
red.red in red, red.blue in blue, blue.blue in red: True True True
the two splits agree on how many indices: 4 of 8 (so they are different splits)
```

**Handedness** (the author's ruling, 2026-11-13) is not the three-finger rule. It is the tilt of the real axis against the perfect imaginary axis; the variance of that tilt produces a swap twist through a regular and an epicyclic precession. A check against the zeta spiral found that the two lobes between zeros are the two signs of the real function Z(t), with the same rotation sense, so the chirality sits in the sign of the carrier rotation; the epicyclic part is not derived (`INTERPRETATION`; wiki 133 §7 item 6).

### 3.5 Zero-divisor chords  `ESTABLISHED`

The product of two basis elements is never zero (e_a·e_b = ±e_(a⊕b)), so "e₃ × e₁₀ = 0" is wrong. The "chord" is a **sum**: e_a ± e_b is a zero-divisor for 42 index pairs {a, b} (84 elements in all), and each has four partners. For the roll, (e₃, e₁₀) and (e₆, e₉) are two such pairs; when both tracks of a pair sound together, mark it.

**Listing 4 — the zero-divisor pairs** (python3 standard library; about a minute; runs cold)

```python
import itertools
def mul(a, b):                                     # Cayley-Dickson product, any power-of-two length
    n = len(a)
    if n == 1: return [a[0] * b[0]]
    h = n // 2; a1, a2, b1, b2 = a[:h], a[h:], b[:h], b[h:]
    cj = lambda x: [x[0]] + [-t for t in x[1:]]
    p, q, r, s = mul(a1, b1), mul(cj(b2), a2), mul(b2, a1), mul(a2, cj(b1))
    return [x - y for x, y in zip(p, q)] + [x + y for x, y in zip(r, s)]
e = lambda k: [1 if i == k else 0 for i in range(16)]
add = lambda a, b, sg: [x + sg * y for x, y in zip(a, b)]
pairs = set()
for a, b, c, d in itertools.product(range(1, 16), repeat=4):
    if len({a, b, c, d}) < 4 or a > b or c > d: continue
    for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        if any(mul(add(e(a), e(b), s1), add(e(c), e(d), s2))): continue
        pairs.add((a, b)); pairs.add((c, d))
print('index pairs {a, b} with a zero-divisor e_a +/- e_b:', len(pairs), '; zero-divisor elements:', 2 * len(pairs))
print('(3, 10) in the list:', (3, 10) in pairs, '; (6, 9) in the list:', (6, 9) in pairs)
print('e3 * e10 =', [i for i, x in enumerate(mul(e(3), e(10))) if x], '(a single unit vector, never zero)')
partners = [(c, d, s2) for c in range(1, 16) for d in range(c + 1, 16) for s2 in (1, -1) if not any(mul(add(e(3), e(10), 1), add(e(c), e(d), s2)))]
print('partners of (e3 + e10) among e_c +/- e_d:', len(partners), partners)
print('first six pairs:', sorted(pairs)[:6])
```

```
index pairs {a, b} with a zero-divisor e_a +/- e_b: 42 ; zero-divisor elements: 84
(3, 10) in the list: True ; (6, 9) in the list: True
e3 * e10 = [9] (a single unit vector, never zero)
partners of (e3 + e10) among e_c +/- e_d: 4 [(4, 13, 1), (5, 12, -1), (6, 15, -1), (7, 14, 1)]
first six pairs: [(1, 10), (1, 11), (1, 12), (1, 13), (1, 14), (1, 15)]
```

### 3.6 The four-cycle oscillator  `ESTABLISHED`

J_N sends a point at radius r and angle θ to radius 1/r and angle θ + π/2. Applying it four times returns the point, so it is a four-step cycle (an oscillator with a quarter-turn each step). Its mirror part (r → 1/r with conjugation) fixes the line σ = ½.

**Listing 5 — the four-cycle** (python3 standard library; runs cold)

```python
import cmath, math
J = lambda z: 1j / z.conjugate()                   # J_N: r -> 1/r, theta -> theta + pi/2
z0 = 0.7 * cmath.exp(0.4j); z = z0
for k in range(1, 5):
    z = J(z); print('J_N^%d(z0): r = %.4f, theta = %.4f rad' % (k, abs(z), cmath.phase(z)))
print('J_N^4(z0) - z0 =', abs(z - z0))
print('J_N fixes the unit circle r = 1 setwise; fixed line of the mirror part: sigma = 1/2')
```

```
J_N^1(z0): r = 1.4286, theta = 1.9708 rad
J_N^2(z0): r = 0.7000, theta = -2.7416 rad
J_N^3(z0): r = 1.4286, theta = -1.1708 rad
J_N^4(z0): r = 0.7000, theta = 0.4000 rad
J_N^4(z0) - z0 = 1.1102230246251565e-16
J_N fixes the unit circle r = 1 setwise; fixed line of the mirror part: sigma = 1/2
```

## 4. Piano and melancholy  (recorded, now explained)

The README's observation that *piano* sits at zero γ₉₈ and *melancholy* at γ₁₉₄ with "E = 5 and E = 10" **does reproduce** in the engine that produced it (`SemanticWordEngine/hyperwebster.py`: γ₉₈ = 231.987235, γ₁₉₄ = 387.222890). What it is: E is the word's length (mean token length: *piano* 5, *space* 5, *melancholy* 10, *manifold space* 6.5) and the zero index is a hash of the letters' character codes into 360 buckets, so anagrams collide. "Melancholy is the minor octave of piano" is therefore a statement that the word has twice the letters. Under the later Monad hash (`VAPMIP/monad.py`) the two words land elsewhere. It is a charming coincidence to play with and a poor basis for a claim; the null test (about 1 in 2,000 word pairs do the same) is in wiki 136 and the Ainulindalë wiki's `CS_SIGMA_EVALUATION.md`.

## 5. What this project reuses

The only executable sound code so far is the `sonification` engine of ValaQuenta (exact just-intonation ratios of 440 Hz, five wavetables; [wiki 08](../../Ainulindale/wiki/08_sonification_engine.md)). New code here should reuse its definitions. The First-Age renderings (`Ainulindale/AgeFirst/original_2026/…/Ainur/`: four WAV files and a `midi/` folder) belong with this repository.

## 6. Not yet done

The return trip −Ĥ_BR as a code path; the numeric A_fermat (to come from the author's April 2026 Riemann–Fermat Horizon conversation); the fractal formulary as a sound-bank source (Ainulindalë `wiki/fractals/_census.md` counts 11,523 formulas); the Yamaha MIDI keyboard test mentioned in the README.
