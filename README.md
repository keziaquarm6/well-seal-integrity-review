# Seal Integrity in Oil and Gas Wells

A literature review of leakage pathways, CO2 degradation of well cement and plugging practice, with worked calculations.

**Author:** Kezia Quarm, B.Tech Petroleum Engineering (First Class Honours), Takoradi Technical University, Ghana
**Date:** December 2026
**Type:** Literature review with illustrative calculations. It reports **no new experimental data**.

## What this is

Wells are a stack of seals: casing, cement, plugs and valves. This review asks how those seals lose tightness over time and what the literature says about measuring and preventing that loss. It covers:

1. Where leaks travel (cement matrix, microannuli, casing corrosion)
2. How CO2 attacks Portland cement, and how the same reactions can open or seal a leak path
3. Plugging and abandonment materials and their long-term performance
4. Sealing at equipment scale (pressure relief valve seat tightness, API 527)
5. Three worked calculations (leak rate through a microannulus, gap versus sound cement, plug length versus bond strength)
6. Research gaps and a proposed laboratory thesis direction

## Contents

| Path | What it holds |
| --- | --- |
| `seal_integrity_review.pdf` / `.md` | The full review (add the exported file here) |
| `calculations/CALCULATIONS.md` | Each equation, its derivation, assumptions and results explained |
| `calculations/seal_calcs.py` | Python script that reproduces every number and figure |
| `data/` | Result tables as CSV |
| `figures/` | Plots produced by the script |

## Reproduce the calculations

```bash
pip install -r requirements.txt
python calculations/seal_calcs.py
```

The script rewrites the CSV files in `data/` and the figures in `figures/`. Inputs sit at the top of the script, so you can change them and rerun.

## Important notes

- Material and interface properties (cement matrix permeability, interface gap range, shear bond strength, water viscosity) come from published measurements, linked in `calculations/CALCULATIONS.md`. The well geometry (7 in casing, 8.5 in hole, 100 m interval, 5 and 20 MPa pressure differences) defines a **hypothetical example well**, not a real one.
- The equations are standard textbook relations. They are simplified: smooth parallel surfaces, laminar flow, incompressible liquid and a constant gap.
- The literature was reviewed from published papers, reports and standards listed in the review's reference section.

## Status

Prepared as a self-directed study alongside graduate applications in petroleum engineering. Comments and corrections are welcome through GitHub issues.
