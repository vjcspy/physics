"""
Numerical utilities — helpers for integration, differentiation, etc.
"""
import numpy as np


def numerical_derivative(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Central difference numerical derivative dy/dx."""
    return np.gradient(y, x)


def numerical_integral(x: np.ndarray, y: np.ndarray) -> float:
    """Trapezoidal numerical integration."""
    return float(np.trapz(y, x))


def rk4_step(f, t, y, dt):
    """Single Runge-Kutta 4th order step: y' = f(t, y)."""
    k1 = dt * np.asarray(f(t, y))
    k2 = dt * np.asarray(f(t + dt / 2, y + k1 / 2))
    k3 = dt * np.asarray(f(t + dt / 2, y + k2 / 2))
    k4 = dt * np.asarray(f(t + dt, y + k3))
    return y + (k1 + 2 * k2 + 2 * k3 + k4) / 6
