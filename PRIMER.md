# UniversalSynth — primer and development TODO

**What this is.** A pet project: a Universal Wavetable Synthesizer, a piano roll and a library of beats, sounds and samples in the spirit of LMMS / FL Studio, whose sound sources come from the mathematics of Ĥ_RB. It is for people who like to play with sound. It makes no scientific claims and it is not an academic build (a CS paper about it may come later). Code is GPL v3. **Nothing here needs the maths to be true to be fun to play; the maths only says what to put in the wavetable.**

**Read this page first.** It points at everything, in one place, and ends with a TODO.

## 1. Where everything is

| What | Where | State |
|---|---|---|
| Maths for players: names, the J chain, six runnable recipes | [`docs/CANONICAL_MATHS.md`](docs/CANONICAL_MATHS.md) | written 2026-11-14; its listings run as written |
| The only sound engine that runs today (exact just-intonation ratios of 440 Hz, five wavetables, quasi-particle rests) | `ValaQuenta/engines/statistics_and_signal/sonification/` (mirror: [`lineage/ValaQuenta_sonification/`](lineage/ValaQuenta_sonification/)); docs: Ainulindalë `wiki/08_sonification_engine.md` | mirrored copy, 2026-11-14 (ValaQuenta `a4c3df9`) |
| First-Age composer scripts (Movement I, electron orbitals, Mars/strong force, beginning of light) | [`lineage/FirstAge_composers/`](lineage/FirstAge_composers/) (from `PtolemyDesktop/Ainulindale/sonification/`, 2026-04) | mirrored; no floating point in the signal chain: exact `Fraction` frequencies and integer sample counts |
| First-Age audio | [`lineage/FirstAge_audio/`](lineage/FirstAge_audio/): the MIDI files (Beethoven ×2, Grieg, Mozart, Prokofiev, Tchaikovsky) and the `carminaburana` and `holst` folders and `Ainulindale_Movement_I_Introduction.wav` (2.3 MB); the other three WAV files (26 MB) stay in `Ainulindale/AgeFirst/…/Ainur/` and are listed with sha256 in `WAV_MANIFEST.txt` | mirrored in part |
| The historic prime semantic hash (word → zero → pitch) | [`lineage/SemanticWordEngine/`](lineage/SemanticWordEngine/) (`hyperwebster.py`, `semantic_engine.py`; **deprecated, superseded by VAPMIP**; kept as the original word-to-zero mapping, where *piano* is γ₉₈ and *melancholy* γ₁₉₄) | mirrored |
| Wavetables and an envelope table generated from the maths | [`wavetables/`](wavetables/) and [`tools/make_wavetables.py`](tools/make_wavetables.py) | new, §4 |
| The canonical maths and its audit | Ainulindalë `wiki/133_canonical_maths.md`, `wiki/135_engine_findings_ledger.md` (every defect found, X-1 …), `wiki/136_the_origin_transcripts_2026_04.md` | current 2026-11-14 |
| A formula bank for modulation and waveshaping | Ainulindalë `wiki/fractals/_census.md`: 213 files, 11,523 formula blocks of the Ultra Fractal formulary (`PtolemyDesktop/Archimedes/Maths/Formula/UFformulary/`) | a source of ideas, not yet used |
| The concept picture (title image) | `images/UniversalSynth.png`: input equation, wavetable morph, harmonic boost, octave control, equation boost, frequency span (200–2000 Hz "hearable range"), spectrum analyser, A/B/C/D slots | design cue only |

**A first beat-synth / piano-roll attempt does not exist yet.** The repositories contain no sequencer, piano roll or envelope code (searched 2026-11-14: no `AudioContext`, ADSR, step-sequencer, LMMS or FL code anywhere in ThePlace except this repository's README design). What exists is the engine of §1 row 2, the First-Age scripts, and the design in `README.md` (16 tracks = 16 sedenion dimensions; the 16-channel MIDI mapping). The TODO below starts from there.

## 2. Two small things found while reading the existing code

1. In `lineage/ValaQuenta_sonification/maths.py` the comment on `strange` says "F#5 (tritone)"; 45/32 × 440 = 618.75 Hz is **D♯5** (a tritone above A is D♯, so "(tritone)" is right and the note name is wrong). `bottom` and `phi_attractor` are both 5/3 × 440 = 733.33 Hz (F♯5, −15.6 cents); calling 5/3 a "golden-ratio approximant" is loose (5/3 = 1.667 against 1.618 is 52 cents); the 8/5 and 13/8 Fibonacci convergents are closer, and `GRAVINON_SAMPLES` already uses 144/89. Several voices share pitches by construction (`nu_mu` = `down` = D6; `nu_tau` = `charm` = E6). Not changed in the mirror; recorded in the ledger (X-59).
2. The mirror of `hyperwebster.py` maps a word to a zero by the sum of its character codes modulo 360 (so *listen*, *silent* and *enlist* all land on zero 164) and its "E" is the word length. It is a toy for exploring; anything that needs words to stay apart should use the VAPMIP hash.

## 3. Sounds the maths suggests (and how each reaches human hearing)

A frequency outside hearing is **raised or lowered by whole octaves** (multiply by 2ᵏ), which keeps its pitch class. The concept picture's "hearable range" is 200–2000 Hz, a span of log₂ 10 = 3.32 octaves. Tags: `ESTABLISHED` = the arithmetic is exact and a listing runs it; `INTERPRETATION` = a way of hearing it; `IDEA` = not tried.

| Sound | Source maths | How to make it | Tag |
|---|---|---|---|
| **Zeta bell / gong** | the zeros γₙ of ζ(s) as partials, amplitude 1/\|ρ\| | additive, partial n at f₀·γₙ/γ₁; inharmonic (ratios 1, 1.487, 1.770, 2.153 …); non-repeating, so a one-shot or a long sample, not a loop (`wavetables/zeta_partials_oneshot_110Hz.wav`) | `ESTABLISHED` / `INTERPRETATION` |
| **Zeta rhythm** | the zero heights as onset times | hits at tₙ = γₙ·k; spacings are *rigid*, not random: variance 0.137 for the first 400 zeros against 1.0 for a random rhythm (GUE 0.178). A "humanise" that is neither a grid nor noise | `ESTABLISHED` |
| **Prime tones** | the Euler-factor circle of prime p turns at ln p | pitch ratio ln p / ln 2, folded into an octave (0, 797, 258, 587, 949 … cents) | `INTERPRETATION` |
| **Prime-gap rhythm** | gaps between primes: 1, 2, 2, 4, 2, 4, 2, 4, 6, 2, 6, 4 … | note durations or step lengths; the mean gap near p is ln p, so the pulse slows as the primes thin out | `ESTABLISHED` |
| **Heartbeat wave** | the explicit formula: ψ(x) − x = −Σ x^ρ/ρ, whose oscillation in u = ln x is H(u) = −2Σ cos(γu − arg ρ)/\|ρ\| | the same zero partials summed as a standing wave in the log of the time axis; "the sound of the primes' fluctuation"; a long drone | `ESTABLISHED` (formula), `INTERPRETATION` |
| **Hermite voices** | eigenfunctions of the quantum harmonic oscillator, ψₙ(x) = Hₙ(x)e^(−x²/2) | single-cycle wavetables, ψ₀ … ψ₇; the ends are ≈ 0 so they loop without a click; ψ₀ is a bell curve, higher n adds lobes and a brighter, more "vocal" tone (`wavetables/hermite_psi0..7.wav`; orthogonal to 3×10⁻¹⁰) | `ESTABLISHED` |
| **Other polynomial wavetables** | Chebyshev, Legendre, Laguerre families (the Transpoly formulas of the formulary) | same method as Hermite; Chebyshev Tₖ is exactly the k-th harmonic | `ESTABLISHED` / `IDEA` |
| **Superexponential decay envelope** | the Dickman function ρ(u) (smooth-number density): ρ = 1 − ln u on [1,2], then falls faster than any exponential | an amplitude envelope: a pluck that dies ever faster (`wavetables/dickman_rho_envelope.csv`; ρ(2) = 0.3069, ρ(3) = 0.0486) | `ESTABLISHED` |
| **Ringing-then-settling envelope** | the Buchstab function ω(u): oscillates and settles at e^(−γ) = 0.5615 | a swell that overshoots and relaxes | `ESTABLISHED` (function), `IDEA` (envelope) |
| **Earth hum** | Schumann modes f = c/(2πR)·√(n(n+1)): 10.59, 18.34, 25.94 Hz … (measured fundamental ≈ 7.83 Hz) | below hearing, so raise by octaves (7.83 Hz × 2⁵ = 250.6 Hz) or use as a sub-bass LFO | `ESTABLISHED` |
| **Hydrogen scales** | Lyman and Balmer line ratios, 1 − 1/n² and ¼ − 1/n² | a scale from the ratios (Lyman, relative to n = 2: 1, 1.185, 1.25, 1.28; Balmer, relative to n = 3: 1, 1.35, 1.512, 1.6), with the series limit as the top | `ESTABLISHED` |
| **Four-step quarter-turn** | J_N: r → 1/r, θ → θ + π/2 (order 4) | a four-phase LFO / a stepped pan-and-invert cycle | `ESTABLISHED` |
| **Pitch, tempo, polarity as one group** | the Add : Scale : Sign laws (the affine group Aff(1, ℝ)): Add = transpose (in log-frequency), Scale = time-stretch, Sign = phase invert; composition obeys the group laws | the three basic operations of an editor, defined once and composed exactly | `ESTABLISHED` (group), `INTERPRETATION` (as an editor model) |
| **Zero-divisor chords** | e_a ± e_b is a zero divisor for 42 index pairs (84 elements), each with four partners | when two tracks of such a pair sound together, flag the chord (the README's "event-horizon chord") | `ESTABLISHED` (the pairs), `INTERPRETATION` (as a chord) |
| **Quasi-particle rests** | phonon, exciton, magnon, roton, plasmon, gravinon as exact sample counts (the gravinon rest is 144/89 of a beat) | rests and fermatas with named lengths | in the existing engine |
| **Extreme frequencies made audible** | e.g. the Planck frequency 1/t_P = 1.855×10⁴³ Hz, 135.0 octaves above 440 Hz | octave-fold the pitch class into range; the pitch class, not the physical frequency, is what you hear | `ESTABLISHED` (arithmetic) |
| **Formula orbits** | iterating one of the 11,523 formulary formulas and reading the real part (or the angle) of the orbit as a waveform | pre-render a few orbits as wavetables and keep the ones that sound good | `IDEA` |
| **Sixteen voices** | the 16 sedenion tracks; hands = the Cayley–Dickson halves e₀–e₇ and e₈–e₁₅; **colours** (Red/Blue) = indices with bit 4 clear / set (a different split, [`docs/CANONICAL_MATHS.md`](docs/CANONICAL_MATHS.md) §3.4) | 16-channel MIDI maps one-to-one onto the sedenion tracks | design |

**Listing 1 — the arithmetic behind the table** (written for this page; needs sympy and mpmath; runs cold in about a minute)

```python
import math, mpmath as mp
from sympy import primerange
p = list(primerange(2, 60)); print('prime gaps (rhythm, in steps):', [b - a for a, b in zip(p, p[1:])][:14])
print('Lyman ratios 1 - 1/n^2 (n = 2..5), relative to n = 2:', [round((1 - 1 / n ** 2) / 0.75, 4) for n in range(2, 6)])
print('Balmer ratios 1/4 - 1/n^2 (n = 3..6), relative to n = 3:', [round((0.25 - 1 / n ** 2) / (0.25 - 1 / 9), 4) for n in range(3, 7)])
tP = 5.391247e-44; fP = 1 / tP
print('Planck frequency 1/t_P = %.3e Hz ; octaves down to 440 Hz: %.1f' % (fP, math.log2(fP / 440)))
print('Schumann 7.83 Hz raised 5 octaves = %.1f Hz ; 10.59 Hz raised 5 octaves = %.1f Hz' % (7.83 * 32, 10.59 * 32))
mp.mp.dps = 15
z = [float(mp.zetazero(n).imag) for n in range(1, 401)]
sp = [(b - a) * math.log(a / (2 * math.pi)) / (2 * math.pi) for a, b in zip(z, z[1:])]     # unfolded: mean spacing 1
m = sum(sp) / len(sp); v = sum((s - m) ** 2 for s in sp) / len(sp)
print('zero spacings, first 400 zeros, unfolded: mean %.3f, variance %.3f (GUE 0.178; a random Poisson rhythm: 1.0)' % (m, v))
```

```
prime gaps (rhythm, in steps): [1, 2, 2, 4, 2, 4, 2, 4, 6, 2, 6, 4, 2, 4]
Lyman ratios 1 - 1/n^2 (n = 2..5), relative to n = 2: [1.0, 1.1852, 1.25, 1.28]
Balmer ratios 1/4 - 1/n^2 (n = 3..6), relative to n = 3: [1.0, 1.35, 1.512, 1.6]
Planck frequency 1/t_P = 1.855e+43 Hz ; octaves down to 440 Hz: 135.0
Schumann 7.83 Hz raised 5 octaves = 250.6 Hz ; 10.59 Hz raised 5 octaves = 338.9 Hz
zero spacings, first 400 zeros, unfolded: mean 0.997, variance 0.137 (GUE 0.178; a random Poisson rhythm: 1.0)
```

**Listing 2 — the wavetables** (`python3 tools/make_wavetables.py`; needs numpy and mpmath)

```
Hermite wavetables psi_0..psi_3: largest off-diagonal overlap / diagonal = 3.27e-10 (orthogonal)
rho(2) = 0.3069 (exact 1 - ln 2 = 0.3069) ; rho(3) = 0.0486 (known 0.0486) ; rho(5) = 3.505e-04
wrote 10 files to wavetables
```

## 4. TODO (direction of development)

Order is a suggestion; each item should be small enough to finish. Failed results stay in the changelog.

**A. Make a sound (smallest useful thing first)**
- [ ] `tools/render.py`: read a wavetable `.wav` and render a note at a given pitch with a simple ADSR envelope to a `.wav` (stdlib `wave`; reuse `generate_tone` from `lineage/FirstAge_composers/ainulindale_sonification_mv1.py`). One file, a command line, no GUI.
- [ ] Envelope editor as data: ADSR plus a user curve loaded from `dickman_rho_envelope.csv`.
- [ ] A wavetable *morph*: linear interpolation between two single-cycle tables over the length of a note (the picture's "wavetable morph" knob).
- [ ] An octave-fold helper (`fold(f, lo=200, hi=2000)`) and its test.

**B. The instrument**
- [ ] A step sequencer (16 steps = 16 sedenion tracks; the beat grid is data, rendered by A).
- [ ] The piano roll with the hand/colour display of `docs/CANONICAL_MATHS.md` §3.4 and zero-divisor pair highlighting.
- [ ] Export 16-channel MIDI and import the First-Age MIDI files from `lineage/FirstAge_audio/midi/`.
- [ ] Equation-in, sound-out: the "Input equation" panel of the concept picture, using the `sonification_data` mapping of the engine.

**C. The maths that is still to be built**
- [ ] **The return trip.** J_green = 0_RB − 0_BR means the sound of Ĥ_RB plus its negative conjugate −Ĥ_BR (the return). The pair has been tested elsewhere (VAPMIP J record) but has no code path here: build it as two voices whose sum is the third.
- [ ] A_fermat (the Fermat-side constant) is **open**; when it is settled in Ainulindalë's wiki 133, add its pitch or ratio as a named voice.
- [ ] Telperion (the primes, from the zeta-zero tree) and Laurelin (the factors, the Fermat side) as the two oscillator banks; prime tones and the heartbeat wave are the Telperion side.
- [ ] Replace the mirrored `hyperwebster.py` word hash with the VAPMIP hash for any "play a sentence" feature.

**D. The library of sounds and samples**
- [ ] Render a starter pack: the eight Hermite voices, the zeta bell, the prime tones as a scale file (`.scl`), the hydrogen scales, Schumann drones (raised), prime-gap and zeta rhythm patterns as MIDI.
- [ ] Name every sample by what produced it (`source_maths_parameters.wav`) and keep the generator next to it, so the sound can be regenerated.

**E. Housekeeping (changelog and TODO will be read a lot)**
- [ ] Keep `CHANGELOG.md` current with a line per change, including what did *not* work.
- [ ] A one-paragraph "what you can ignore" at the top of each doc for people who just want to make beats.
- [ ] A CS paper on the engine is planned by the author; it would follow the project's `cs-paper-code-conventions` (code shown as listings that run).
