# Si-SiC-PN-Junction-Simulation
Python-based computational modeling of silicon (Si) and silicon carbide (4H-SiC) PN junction power diodes, investigating carrier transport, quantum tunneling, reverse breakdown, temperature dependence, and power losses through semiconductor physics and numerical simulations.


# Computational Modeling of Silicon and Silicon Carbide PN Junctions

### Carrier Transport, Quantum Tunneling, and Reverse Breakdown

## Project Overview

This project develops a Python-based computational framework for modeling and comparing silicon (Si) and 4H-silicon carbide (4H-SiC) PN junction power diodes.

The simulation investigates how fundamental semiconductor material properties influence carrier transport, depletion regions, electric field distributions, current-voltage characteristics, quantum tunneling, and reverse breakdown.

## Motivation

Wide-bandgap semiconductors such as silicon carbide offer significant advantages in high-voltage, high-temperature, and high-efficiency power electronics.

This project explores the underlying semiconductor physics responsible for these advantages while connecting theoretical device behavior to practical power engineering applications.

Inspired by ECEN 370 (Electronic Properties of Materials) at Texas A&M University, this project combines semiconductor physics, applied mathematics, computational modeling, and power electronics.

## Research Question

How do the fundamental material properties of silicon and 4H-silicon carbide influence PN junction electrostatics, carrier transport, reverse breakdown, and power diode performance under varying electrical and thermal conditions?

## Project Objectives

- Model semiconductor material properties and carrier concentrations.
- Calculate built-in potential and depletion region widths.
- Simulate electric field distributions and energy band diagrams.
- Compare forward and reverse bias I-V characteristics.
- Investigate quantum tunneling and Zener breakdown.
- Model avalanche breakdown mechanisms.
- Analyze temperature dependence and power losses.
- Validate computational results against published scientific literature.

## Development Roadmap

- [ ] Phase 1: Research and semiconductor material parameters
- [ ] Phase 2: PN junction modeling and depletion regions
- [ ] Phase 3: Electric field distributions and energy band diagrams
- [ ] Phase 4: Forward and reverse bias I-V characteristics
- [ ] Phase 5: Quantum tunneling and reverse breakdown
- [ ] Phase 6: Temperature dependence and power losses
- [ ] Phase 7: Validation against published data
- [ ] Phase 8: Final documentation and visualization

## Technologies

| Technology | Application |
|---|---|
| Python | Computational modeling |
| NumPy | Numerical calculations |
| SciPy | Numerical integration and equation solving |
| Matplotlib | Scientific visualization |
| Git/GitHub | Version control and documentation |

## Planned Repository Structure

```text
Si-SiC-PN-Junction-Simulation/
├── docs/
│   ├── project_proposal.md
│   ├── roadmap.md
│   ├── engineering_log.md
│   ├── theory.md
│   ├── references.md
│   └── material_parameters.md
├── src/
│   ├── constants.py
│   ├── materials.py
│   ├── pn_junction.py
│   ├── electric_field.py
│   ├── carrier_transport.py
│   ├── breakdown.py
│   └── thermal.py
├── data/
├── figures/
├── tests/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Engineering Applications

This project explores semiconductor device behavior relevant to:

- High-voltage power electronics
- Electric vehicle power conversion
- Renewable energy systems
- Industrial power converters
- Semiconductor device design
- Wide-bandgap semiconductor technology
- High-temperature electronics

## Expected Results

The completed simulation will provide quantitative comparisons between silicon and silicon carbide PN junctions, including:

- Intrinsic carrier concentration versus temperature
- Depletion width versus applied voltage
- Electric field distributions
- Energy band diagrams
- Forward and reverse I-V characteristics
- Tunneling probability versus electric field
- Reverse breakdown voltage versus doping concentration
- Power losses under varying operating conditions

## Model Scope and Limitations

The initial simulation will use a one-dimensional abrupt PN junction model. Additional physical mechanisms and temperature-dependent material properties will be incorporated throughout development.

The project is intended as an analytical and numerical investigation of semiconductor device physics rather than a replacement for commercial TCAD software.

Model assumptions, limitations, and validation methods will be documented throughout the project.

## Project Status

**Status:** In Development

**Current Phase:** Phase 1 — Research and Semiconductor Material Parameters

**Started:** December 2026

## Author

**Caden D'Souza**

Bachelor of Science in Electrical Engineering

Minor in Mathematics

Texas A&M University

## References

Scientific literature, textbooks, and material parameter sources will be documented in `docs/references.md` as the project progresses.





Virtual startup codeblock:

cd "C:\Users\caden\OneDrive\Desktop\Modeling of Si and SiC PN Junctions\Si-SiC-PN-Junction-Simulation"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -q





GitHub Commit:

git add .
git commit -m "Implement PN junction device model and bias classification"
git push





