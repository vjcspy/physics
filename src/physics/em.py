"""
Electromagnetism helper functions — circuits, RC/RL, basic sensor math.
"""
import numpy as np


# ---------- Ohm's Law ----------

def ohms_law(v=None, i=None, r=None):
    """Solve V = IR for the missing quantity."""
    given = sum(x is not None for x in [v, i, r])
    if given != 2:
        raise ValueError("Provide exactly 2 of v, i, r")
    if v is None:
        return i * r
    if i is None:
        return v / r
    return v / i


# ---------- RC Circuit ----------

def rc_charging(v0: float, t: float | np.ndarray, r: float, c: float) -> float | np.ndarray:
    """Voltage across capacitor during charging: V(t) = V₀(1 − e^{−t/RC})"""
    tau = r * c
    return v0 * (1 - np.exp(-t / tau))


def rc_discharging(v0: float, t: float | np.ndarray, r: float, c: float) -> float | np.ndarray:
    """Voltage across capacitor during discharging: V(t) = V₀ e^{−t/RC}"""
    tau = r * c
    return v0 * np.exp(-t / tau)


# ---------- Power ----------

def power(v: float, i: float) -> float:
    """P = VI"""
    return v * i


def power_resistor(i: float, r: float) -> float:
    """P = I²R"""
    return i**2 * r
