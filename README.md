# 🚀 Physics & Mechatronics — Learning from Scratch

A hands-on journey through **physics fundamentals** to **mechatronics**, with Python notebooks, simulations, and real experiments.

## 📂 Repository Structure

```
physics/
├── notebooks/         # Jupyter notebooks (main learning content)
│   ├── 00_setup/           Python math & units refresher
│   ├── 01_mechanics/       Kinematics, Newton, energy, momentum
│   ├── 02_oscillations_signals/   SHM, damping, Fourier
│   ├── 03_electricity_magnetism/  DC circuits, RC/RL/RLC, sensors
│   ├── 04_thermo_fluids/          Thermo basics, heat transfer, fluids
│   ├── 05_mechatronics_bridge/    State-space, PID, system ID
│   └── _sandbox/           Quick experiments (deletable)
├── src/               # Reusable Python modules
│   ├── physics/       units · mechanics · em
│   ├── mechatronics/  signals · control · simulation
│   └── utils/         plotting · numerics
├── notes/             # Markdown reference docs
│   ├── glossary.md
│   └── formula-sheet.md
├── data/              # Raw & processed measurement data
├── assets/            # Images, PDFs, diagrams
├── experiments/       # Real-world lab experiments
└── exports/           # PDF/HTML notebook exports
```

## 🛠 Setup

```bash
# Clone
git clone <repo-url> && cd physics

# Create venv & install deps
uv sync

# Launch Jupyter
jupyter lab
```

## 📖 Learning Path

| # | Topic | Key Concepts |
|---|-------|-------------|
| 0 | Setup | Python math, units, dimensional analysis |
| 1 | Mechanics | Kinematics, Newton's laws, energy, momentum |
| 2 | Oscillations & Signals | SHM, damping, Fourier analysis |
| 3 | E&M | DC circuits, RC/RL/RLC, sensors |
| 4 | Thermo & Fluids | Thermodynamics, heat transfer, fluid basics |
| 5 | Mechatronics Bridge | State-space modeling, PID control, system ID |

## 📝 Notes

- **[Glossary](notes/glossary.md)** — Key terms and definitions
- **[Formula Sheet](notes/formula-sheet.md)** — Essential equations by topic

---
*Happy learning! 🎓*
