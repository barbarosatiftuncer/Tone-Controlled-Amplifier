"""Frequency response of the pre-amplifier and tone control stage.

Small-signal nodal analysis of the schematic in docs/images/schematic.jpg.
Assumptions: BC547 with beta = 100, volume at maximum, no load on the output.

Usage: python frequency_response.py      (needs numpy and matplotlib)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

VCC, BETA, VBE, VT = 12.0, 100.0, 0.7, 0.02585
R6, R7, R8 = 1e6, 15e3, 680.0                    # bias, collector, emitter
R9, R10, R11, R12, R13 = 5.6e3, 4.7e3, 10e3, 2.2e3, 2.2e3
C3, C4 = 100e-9, 4.7e-6                          # coupling
C5, C10 = 4.7e-9, 470e-9                         # treble
C6, C9 = 100e-9, 47e-9                           # mid
C7, C8 = 470e-9, 330e-9                          # bass
POT = 100e3


def bias():
    """DC operating point of the collector-feedback stage."""
    ib = (VCC - VBE) / (R6 + (BETA + 1) * (R7 + R8))
    ic = BETA * ib
    vc = VCC - (BETA + 1) * ib * R7
    ve = (BETA + 1) * ib * R8
    return ic, vc, ve


def gain(f, bass=0.5, mid=0.5, treble=0.5):
    """Complex gain from input to tone control output. Pots: 0 = cut, 1 = boost."""
    ic, _, _ = bias()
    gm = ic / VT
    rpi = BETA / gm
    names = "b e c t o w bl br ml mr mw tl tr".split()
    n = {k: i for i, k in enumerate(names)}
    out = np.empty(len(f), complex)
    for k, w in enumerate(2 * np.pi * f):
        y = np.zeros((len(n), len(n)), complex)
        i = np.zeros(len(n), complex)

        def add(a, b, g):
            for p, q in ((a, b), (b, a)):
                if p != "0":
                    y[n[p], n[p]] += g
                    if q != "0":
                        y[n[p], n[q]] -= g

        def res(a, b, r):
            add(a, b, 1 / max(r, 1.0))

        def cap(a, b, c):
            add(a, b, 1j * w * c)

        def pot(cut, wiper, boost, x):
            res(cut, wiper, POT * x)
            res(wiper, boost, POT * (1 - x))

        # Pre-amplifier, driven by a 1 V source through C3
        cap("b", "0", C3)
        i[n["b"]] += 1j * w * C3
        res("b", "e", rpi)
        res("e", "0", R8)
        res("b", "c", R6)
        res("c", "0", R7)
        for node, s in (("c", 1), ("e", -1)):
            y[n[node], n["b"]] += s * gm
            y[n[node], n["e"]] -= s * gm
        cap("c", "t", C4)
        # Bass
        res("bl", "0", R10)
        res("br", "t", R11)
        cap("bl", "w", C7)
        cap("w", "br", C8)
        pot("bl", "w", "br", bass)
        res("w", "o", R9)
        # Mid
        res("ml", "0", R12)
        res("mr", "t", R13)
        cap("ml", "mr", C9)
        pot("ml", "mw", "mr", mid)
        cap("mw", "o", C6)
        # Treble
        cap("tl", "0", C10)
        cap("tr", "t", C5)
        pot("tl", "o", "tr", treble)
        out[k] = np.linalg.solve(y, i)[n["o"]]
    return out


def db(x):
    return 20 * np.log10(np.abs(x))


def plot():
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                         "axes.spines.right": False, "savefig.dpi": 200})
    f = np.logspace(np.log10(20), np.log10(20e3), 400)
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.8), sharey=True, layout="constrained")
    styles = [(1.0, "Full boost", "#C2410C", "-"), (0.5, "Centre", "#4B5563", "--"),
              (0.0, "Full cut", "#1D4ED8", "-.")]
    for ax, name in zip(axes, ("bass", "mid", "treble")):
        for x, label, color, ls in styles:
            ax.semilogx(f, db(gain(f, **{name: x})), color=color, ls=ls, lw=2,
                        label=label if name == "bass" else None)
        ax.set_title(f"{name.capitalize()} control", loc="left", fontsize=11)
        ax.set_xticks([20, 100, 1000, 10000], ["20", "100", "1k", "10k"], fontsize=10)
        ax.set_xlim(18, 22e3)
        ax.margins(y=0.06)
        ax.grid(alpha=0.25)
        ax.set_xlabel("Frequency (Hz)")
    axes[0].set_ylabel("Gain, input to tone output (dB)")
    fig.legend(loc="outside lower center", ncols=3, frameon=False, fontsize=10)
    return fig


if __name__ == "__main__":
    ic, vc, ve = bias()
    print(f"Bias: Ic = {ic * 1e3:.2f} mA, Vc = {vc:.1f} V, Ve = {ve:.2f} V")
    pts = np.array([50.0, 100.0, 1000.0, 10000.0])
    print("Hz".ljust(16), *(f"{p:8.0f}" for p in pts))
    for name in ("bass", "mid", "treble"):
        for x, label in ((1, "boost"), (0.5, "centre"), (0, "cut")):
            print(f"{name} {label}".ljust(16), *(f"{v:8.1f}" for v in db(gain(pts, **{name: x}))))
    path = Path(__file__).resolve().parent.parent / "docs/images/frequency-response.png"
    plot().savefig(path)
    print("Saved", path.name)
