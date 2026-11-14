# Changelog — UniversalSynth

Format: `[vX.Y.Z] YYYY-MM-DD — Description`

UniversalSynth versions track the sonification capability of the SMMIP framework.
The mathematics being sonified (PtolemyHolcus engine state) is the canonical
reference; UniversalSynth makes it audible.

---

## [lineage] 2026-11-14 — Primer, mirrored sources, wavetables

### Added
- `PRIMER.md` — one-page overview of where everything is, the sounds the maths suggests (with tags), and the development TODO.
- `lineage/` — mirrors: the ValaQuenta sonification engine, the First-Age composer scripts, the First-Age MIDI files and Movement I WAV, and the deprecated SemanticWordEngine (historic word → zero hash).
- `tools/make_wavetables.py` and `wavetables/` — eight Hermite single-cycle tables, a zeta-partials one-shot, and the Dickman envelope table.
### Found (not changed)
- In the mirrored engine, the `strange` pitch is D♯5, not F♯5; `phi_attractor` = 5/3 is not a close golden-ratio approximant.
- No sequencer, piano-roll or envelope code existed anywhere in the repositories; none is claimed here.

---

## [docs] 2026-11-14 — Canonical maths for players

### Added
- `docs/CANONICAL_MATHS.md` — names and letters, the Two Trees in musical terms, six runnable
  recipes (zeta-zero partials, Schumann tones, prime tones, hands versus colours, zero-divisor
  chords, the J_N four-cycle), the piano/melancholy explanation, and what is not yet built.
### Changed
- `README.md` — hands and colours separated (the left=Blue / right=Red labels withdrawn); handedness
  section replaced by the settled statement; pointer to the new page.
- No code was changed.

---

## [v0.2.0] 2026-05-30 — TDI v3.0 Integration

**Cross-referenced with PtolemyHolcus v3.0.0 — Tuning the TDI.**

### Updated
- `README.md` — TDI context section added: H_hat_RB (crankshaft) / Sedenion
  (camshaft) / Monad (ECU) mapped to sonification roles; BAO convergence at
  OMEGA_ZS = 0.56714 as idle frequency; cross-reference to PtolemyHolcus v3.0
  Tuning-the-Engine wiki
- `README.md` — Related repositories table expanded: PtolemyHolcus, PtolemyDesktop,
  SemanticWordEngine, DerivationEngine all cross-referenced
- `README.md` — "Ptolemy" → "PtolemyHolcus / PtolemyDesktop" throughout

### Added
- `TODO.md` — Full implementation roadmap: core synthesis engines, signal sources,
  output layer, TDI integration, PtolemyDesktop integration, examples

### Engine state at this version
- PtolemyHolcus v3.0.0: compression ignition confirmed 2026-05-27
- BAO convergence: OMEGA_ZS = 0.56714 — the idle frequency this engine will render
- SELF_EQUATION fixed point confirmed: constructive Gödel II result
- Android TDI Seeder: five corpora acquired across three Prime Directives

---

## [v0.1.0] 2025 — Repository Established

**Initial README: mathematical sources, architecture, Riemann zero chord.**

### Added
- `README.md` — J_N anti-Möbius oscillator, spherical harmonic modes, Schumann
  cavity, Chladni node geometry, Cayley-Dickson timbral engine, Riemann zero chord
  (first 20 zeros), ValaQuenta bridge, planned architecture tree

---

## Versioning

| Target | Version | Description |
|---|---|---|
| v0.x | Architecture spec | README and TODO only — no executable code |
| v1.x | Core engines | standing_wave, zeta_harmonics, schumann implemented |
| v2.x | TDI live drive | Real-time stream from Monad ECU state |
| v3.x | PtolemyDesktop | Archimedes Face integration, Chladni sync |
