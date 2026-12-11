# Worked calculations: explained

These calculations show how large leak and holding effects can be in a well seal. Material and interface properties come from published measurements (listed under Sources below). The well geometry defines a hypothetical example well. The results are illustrations, not results for any real well.

## 1. Leak rate through a microannulus

**Situation.** After cementing, a thin gap (a microannulus) can form between cement and casing. Fluid can flow along the gap.

**Model.** Treat the gap as two parallel plates a distance `h` apart, wrapped around a casing of outer diameter `D`. For slow, steady (laminar) flow of a liquid, viscous flow between plates gives the cubic law:

```
Q = (pi * D * h^3 * dP) / (12 * mu * L)
```

- `Q` volume flow rate (m^3/s)
- `D` casing outer diameter (m). The flow area is the gap width `h` times the circumference `pi * D`.
- `h` gap thickness (m)
- `dP` pressure difference along the gap (Pa)
- `mu` liquid viscosity (Pa.s)
- `L` length of the cemented interval (m)

**Where it comes from.** Between two plates, the velocity profile is parabolic. Integrating it over the gap gives a flow per unit width of `h^3 * dP / (12 * mu * L)`. Multiplying by the width `pi * D` gives the equation above.

**Equivalent permeability.** Comparing with Darcy's law, the gap behaves like a medium with permeability `k = h^2 / 12`.

**Inputs.** Example well: D = 0.1778 m (7 in), L = 100 m, dP = 5 MPa. Viscosity mu = 1.002 mPa.s (water at 20 C, standard value). Gaps: 5 and 100 um (field range for leaky wells), 6.8 um (measured undamaged cement-casing interface), 20 um (low end of flawed specimens), 50 um (mid-range), 300 um (top of modelling range).

| Gap h (micrometres) | Flow (litres per day) | Equivalent permeability (darcy) | Multiple of sound-cement flow |
| --- | --- | --- | --- |
| 5 | 0.025 | 2.1 | 49 |
| 6.8 | 0.063 | 3.9 | 124 |
| 20 | 1.6 | 34 | 3,160 |
| 50 | 25 | 211 | 49,400 |
| 100 | 201 | 844 | 395,000 |
| 300 | 5,419 | 7,600 | 10.7 million |

The "multiple of sound-cement flow" compares each gap with the flow through the whole sound cement sheath in section 2 (about 0.0005 litres per day). The 6.8 micrometre row is the measured, undamaged cement-casing interface.

**What it shows.** Flow goes with the **cube** of the gap. A tenfold wider gap (5 to 50 micrometres) gives a thousandfold more flow. A gap too thin to see can still pass litres per day.

## 2. A gap compared with sound cement

**Model.** Flow through the cement matrix along the sheath follows Darcy's law:

```
Q_m = (k * A * dP) / (mu * L),   A = (pi / 4) * (D_hole^2 - D^2)
```

- `k` matrix permeability (m^2)
- `A` cross-sectional area of the cement sheath between the casing and the hole (m^2)
- `D_hole` hole diameter (m)

**Inputs.** k = 1e-17 m^2 (measured intact Class G cement matrix, 1.3e-17 m^2 in one sample), sheath area A = pi/4 (0.2159^2 - 0.1778^2) = 0.01178 m^2. Other inputs as in section 1. Result: the whole sound sheath passes about 0.0005 L/day; the equal-flow gap is 1.36 um.

**Result.** The whole sound sheath passes about **0.0005 litres per day**. A 6.8 micrometre gap (the measured undamaged interface) leaks about 120 times more, a 5 micrometre gap about 49 times more, and a 50 micrometre gap about 49,000 times more. Setting the two flows equal gives a gap of only **1.4 micrometres**.

**What it shows.** A cement core with very low permeability tells you little about whether a well leaks, because the flow follows the interface and not the bulk cement.

## 3. Plug length and bond strength

**Situation.** A cement plug is held in place by shear at its interface with the casing or rock.

**Model.** The pressure force on the plug cross-section must be carried by the shear force on its wall:

```
dP * (pi * D^2 / 4) = tau * (pi * D * L)   ->   L = (dP * D) / (4 * tau)
```

- `dP` pressure difference across the plug (Pa)
- `D` hole diameter (m)
- `tau` shear bond strength (Pa)
- `L` minimum plug length (m)

**Inputs.** dP = 20 MPa, D = 0.2159 m (8.5 in). Bond strength tau = 1.1 MPa (measured mean cohesion) and 2.2 MPa (mean plus one SD). Results: 0.98 m and 0.49 m.

| Shear bond strength (MPa) | Minimum plug length (m) |
| --- | --- |
| 0.5 | 2.16 |
| 1.0 | 1.08 |
| 2.0 | 0.54 |

**What it shows.** Doubling the bond strength halves the length needed. This covers mechanical holding only. It says nothing about leakage along the interface. Real designs add safety factors and follow minimum plug lengths set by regulators. The bond strength must be measured, and it is one of the properties that CO2 exposure may change.

## Limits of the calculations

- The cubic law assumes smooth parallel surfaces, a constant gap, laminar flow and an incompressible liquid. Real gaps are rough and uneven.
- Gas is compressible, so gas leak rates need a different form of the equation.
- Chemical reactions and pressure cycles change the gap over time. This is why a laboratory study that follows the same specimen through repeated exposures would add information the equations cannot.
- The example-well geometry is hypothetical. Use measured values for a real well.

## Sources

- Sandia report on oil and gas flow through fractures and along interfaces in well cement: https://www.osti.gov/servlets/purl/1489868 (matrix permeability 1.3e-17 m^2; apertures about 20 to >100 um; field range 5 to 100 um, citing Checkai et al. 2013)
- Shear strength and permeability of the cement-casing interface, Int. J. Greenhouse Gas Control 95: https://www.osti.gov/biblio/1699482 (cohesion 1.1 +/- 1.1 MPa; friction angle 43.4 +/- 2.0 deg; aperture 6.8 +/- 1.0 um)
- Early-age Class G cement triaxial permeability: https://www.osti.gov/servlets/purl/1602133 (0.17 to 4 microdarcy)
- Water viscosity at 20 C: https://srd.nist.gov/jpcrdreprint/1.555581.pdf
- Gap range up to 300 um: https://arxiv.org/pdf/2303.11043

The input values above were taken from these sources' abstracts and excerpts. They have not been checked against the full texts.
