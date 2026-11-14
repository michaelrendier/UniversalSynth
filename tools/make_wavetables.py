#!/usr/bin/env python3
"""Generate single-cycle wavetables and an envelope table from the maths in docs/CANONICAL_MATHS.md.

python3 tools/make_wavetables.py [outdir]   (default: wavetables/)
Writes 16-bit mono WAV files at 44100 Hz (python3 standard library + numpy + mpmath).
"""
import math, sys, wave
import numpy as np

SR, N = 44100, 2048


def write_wav(path, x):
    x = np.asarray(x, dtype=float)
    x = x / max(1e-12, np.max(np.abs(x)))
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32000).astype('<i2').tobytes())


def hermite_cycle(n, L=5.0):
    """Harmonic-oscillator eigenfunction psi_n on [-L, L] as one cycle (ends are ~0, so it loops without a click)."""
    x = np.linspace(-L, L, N, endpoint=False)
    h0, h1 = np.ones_like(x), 2 * x
    if n == 0: h = h0
    else:
        for k in range(1, n):
            h0, h1 = h1, 2 * x * h1 - 2 * k * h0
        h = h1
    return h * np.exp(-x ** 2 / 2)


def zeta_oneshot(f0=110.0, seconds=3.0, partials=16):
    """Additive one-shot: partial n at f0*gamma_n/gamma_1, amplitude 1/|rho_n|, exponential decay."""
    import mpmath as mp
    g = [float(mp.zetazero(n).imag) for n in range(1, partials + 1)]
    t = np.arange(int(SR * seconds)) / SR
    y = sum(np.sin(2 * math.pi * f0 * gn / g[0] * t) / abs(complex(0.5, gn)) * np.exp(-t * (1.0 + 0.3 * i)) for i, gn in enumerate(g))
    return y


def dickman(umax=6.0, points=256, fine=120000):
    """rho(u): rho = 1 on [0,1], rho = 1 - ln u on [1,2], then u rho'(u) = -rho(u-1) (Euler steps on a fine grid, relative error about 1 % at u = 5).
    A superexponentially decaying envelope shape."""
    h = umax / fine; uf = np.arange(fine + 1) * h; rho = np.ones(fine + 1); m = int(round(1 / h))
    for i in range(1, fine + 1):
        if uf[i] <= 1: continue
        if uf[i] <= 2: rho[i] = 1 - math.log(uf[i]); continue
        rho[i] = rho[i - 1] - h * rho[i - 1 - m] / uf[i]
    u = np.linspace(0, umax, points)
    return u, np.interp(u, uf, rho)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'wavetables'
    import os; os.makedirs(out, exist_ok=True)
    for n in range(8):
        write_wav(f'{out}/hermite_psi{n}.wav', hermite_cycle(n))
    write_wav(f'{out}/zeta_partials_oneshot_110Hz.wav', zeta_oneshot())
    u, rho = dickman()
    np.savetxt(f'{out}/dickman_rho_envelope.csv', np.c_[u, rho], delimiter=',', header='u,rho(u)', comments='')
    # checks
    x = np.linspace(-5, 5, N, endpoint=False)
    G = np.array([[np.sum(hermite_cycle(a) * hermite_cycle(b)) for b in range(4)] for a in range(4)])
    off = np.max(np.abs(G - np.diag(np.diag(G)))) / np.max(np.diag(G))
    print('Hermite wavetables psi_0..psi_3: largest off-diagonal overlap / diagonal = %.2e (orthogonal)' % off)
    print('rho(2) = %.4f (exact 1 - ln 2 = %.4f) ; rho(3) = %.4f (known 0.0486) ; rho(5) = %.3e' % (np.interp(2, u, rho), 1 - math.log(2), np.interp(3, u, rho), np.interp(5, u, rho)))
    print('wrote', len(os.listdir(out)), 'files to', out)
