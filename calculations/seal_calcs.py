"""Seal-integrity worked calculations for the literature review.

Inputs fall in two groups.
  1. Material and interface properties: taken from measurements in the
     literature (sources are given beside each value and in the review).
  2. Example-well scenario: casing size, hole size, interval length and
     pressure difference. These DEFINE a hypothetical example well. They are
     not measurements of any real well.

Run:  python calculations/seal_calcs.py
Writes: data/microannulus_leak_rate.csv, data/plug_length.csv,
        figures/leak_rate_vs_gap.png, figures/plug_length_vs_bond_strength.png
"""
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "figures").mkdir(exist_ok=True)

DARCY = 9.869233e-13        # m^2 per darcy
MILLIDARCY = 9.869233e-16   # m^2 per millidarcy

# ---- 1. Property values from the literature -------------------------------
# Intact (sound) Class G well cement matrix permeability: 1e-17 m^2
#   Stormont et al., Sandia report on oil and gas flow through fractures and
#   along interfaces in well cement (2018): 1.3e-17 m^2 measured (sample ICZ01),
#   1e-17 m^2 in the executive summary.
K_MATRIX = 1.0e-17            # m^2

# Hydraulic apertures of cement flaws and interfaces (micrometres)
#   5 and 100: field range for leaky wells (Checkai et al. 2013, cited in the
#              Sandia report above)
#   6.8:       undamaged cement-casing interface, measured (shear strength and
#              permeability of the cement-casing interface, IJGGC vol. 95)
#   20:        low end of flawed laboratory specimens (about 20 to >100 um)
#   300:       upper end of the range used in leakage models (arXiv:2303.11043)
GAPS_UM = [5, 6.8, 20, 50, 100, 300]

# Cement-casing interface shear strength (IJGGC vol. 95):
#   cohesion 1.1 +/- 1.1 MPa, friction angle 43.4 +/- 2.0 degrees.
COHESION_MPA = 1.1
COHESION_SD_MPA = 1.1

# Water viscosity at 20 C: 1002.0 micro-Pa.s (recommended standard value,
#   NIST/JPCRD reprint of Kestin et al. viscosity tables).
MU = 1.002e-3                 # Pa.s

# ---- 2. Example-well scenario (defined, not measured) ----------------------
D = 0.1778       # casing outer diameter, m (7 in, standard casing size)
D_HOLE = 0.2159  # hole diameter, m (8.5 in, standard bit size)
L = 100.0        # cemented interval length, m
DP = 5.0e6       # pressure difference along the gap, Pa (5 MPa)
DP_PLUG = 20.0e6 # pressure difference across the plug, Pa (20 MPa)

# Cement sheath cross-section between casing and hole (concentric)
A_SHEATH = math.pi / 4 * (D_HOLE**2 - D**2)  # m^2

# Plug example: bond strength = cohesion mean and mean + 1 SD
TAUS_MPA = [COHESION_MPA, COHESION_MPA + COHESION_SD_MPA]


def q_microannulus(h):
    """Cubic law: Q = pi*D*h^3*dP / (12*mu*L) for laminar liquid flow."""
    return math.pi * D * h**3 * DP / (12 * MU * L)


def q_matrix():
    """Darcy flow along the sheath: Q = k*A*dP / (mu*L), A = annulus area."""
    return K_MATRIX * A_SHEATH * DP / (MU * L)


def plug_length(tau_pa):
    """Force balance: dP*pi*D^2/4 = tau*pi*D*L  ->  L = dP*D/(4*tau)."""
    return DP_PLUG * D_HOLE / (4 * tau_pa)


def main():
    qm = q_matrix()
    rows = []
    for g in GAPS_UM:
        h = g * 1e-6
        q = q_microannulus(h)
        rows.append({
            "gap_um": g,
            "Q_m3_per_s": f"{q:.4e}",
            "Q_litres_per_day": f"{q * 86400 * 1000:.4g}",
            "equiv_permeability_darcy": f"{(h * h / 12) / DARCY:.4g}",
            "ratio_to_sound_matrix": f"{q / qm:.4g}",
        })
    with open(ROOT / "data" / "microannulus_leak_rate.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    h_equal = (12 * MU * L * qm / (math.pi * D * DP)) ** (1 / 3)
    print(f"Sound matrix flow: {qm * 86400 * 1000:.4g} litres/day")
    print(f"Gap with the same flow as the whole sound sheath: {h_equal * 1e6:.2f} micrometres")
    for r in rows:
        print(r)

    plug_rows = [{"tau_MPa": t, "min_plug_length_m": f"{plug_length(t * 1e6):.3f}"} for t in TAUS_MPA]
    with open(ROOT / "data" / "plug_length.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(plug_rows[0]))
        w.writeheader()
        w.writerows(plug_rows)
    print(plug_rows)

    # Figure 1: leak rate vs gap (log-log) with the sound-matrix level
    hs = [10 ** (x / 20) for x in range(0, 61)]  # 1 to 1000 um
    qs = [q_microannulus(h * 1e-6) * 86400 * 1000 for h in hs]
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.loglog(hs, qs, lw=2, label="Microannulus (cubic law)")
    ax.axhline(qm * 86400 * 1000, color="tab:red", ls="--", label="Entire sound cement sheath (k = 1e-17 m^2)")
    ax.axvspan(5, 100, color="grey", alpha=0.12, label="Field range for leaky wells (5-100 um)")
    ax.set_xlabel("Gap h (micrometres)")
    ax.set_ylabel("Liquid leak rate (litres per day)")
    ax.set_title("Leak rate rises with the cube of the gap\n(example well; literature property values)")
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(True, which="both", alpha=0.3)
    fig.tight_layout()
    fig.savefig(ROOT / "figures" / "leak_rate_vs_gap.png", dpi=200)
    plt.close(fig)

    # Figure 2: plug length vs bond strength
    taus = [0.25 + 0.05 * i for i in range(0, 36)]
    ls = [plug_length(t * 1e6) for t in taus]
    fig, ax = plt.subplots(figsize=(6.5, 4.0))
    ax.plot(taus, ls, lw=2)
    ax.set_xlabel("Shear bond strength (MPa); measured cohesion 1.1 +/- 1.1 MPa")
    ax.set_ylabel("Minimum plug length (m)")
    ax.set_title("Minimum plug length for a 20 MPa differential\n(8.5 in hole; mechanical holding only)")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(ROOT / "figures" / "plug_length_vs_bond_strength.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
