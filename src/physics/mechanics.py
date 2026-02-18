"""
Mechanics helper functions — kinematics, Newton's laws, energy.
"""
import numpy as np


# ---------- Kinematics (1-D, constant acceleration) ----------

def position(x0: float, v0: float, a: float, t: float | np.ndarray) -> float | np.ndarray:
    """x = x₀ + v₀t + ½at²"""
    return x0 + v0 * t + 0.5 * a * t**2


def velocity(v0: float, a: float, t: float | np.ndarray) -> float | np.ndarray:
    """v = v₀ + at"""
    return v0 + a * t


def velocity_from_displacement(v0: float, a: float, dx: float) -> float:
    """v² = v₀² + 2aΔx  →  v"""
    return np.sqrt(v0**2 + 2 * a * dx)


# ---------- Newton ----------

def force(m: float, a: float) -> float:
    """F = ma"""
    return m * a


def gravitational_force(m: float, g: float = 9.81) -> float:
    """Weight = mg"""
    return m * g


# ---------- Energy ----------

def kinetic_energy(m: float, v: float) -> float:
    """KE = ½mv²"""
    return 0.5 * m * v**2


def potential_energy_gravity(m: float, h: float, g: float = 9.81) -> float:
    """PE = mgh"""
    return m * g * h


def potential_energy_spring(k: float, x: float) -> float:
    """PE = ½kx²"""
    return 0.5 * k * x**2


# ---------- Momentum ----------

def momentum(m: float, v: float) -> float:
    """p = mv"""
    return m * v
