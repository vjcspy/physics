"""
Control systems utilities — PID, step response.
"""
import numpy as np


class PIDController:
    """Simple discrete PID controller."""

    def __init__(self, kp: float, ki: float, kd: float, dt: float):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.dt = dt
        self._integral = 0.0
        self._prev_error = 0.0

    def reset(self):
        self._integral = 0.0
        self._prev_error = 0.0

    def update(self, error: float) -> float:
        """Compute control output for given error."""
        self._integral += error * self.dt
        derivative = (error - self._prev_error) / self.dt
        self._prev_error = error
        return self.kp * error + self.ki * self._integral + self.kd * derivative


def step_response_first_order(K: float, tau: float, t: np.ndarray) -> np.ndarray:
    """First-order system step response: y(t) = K(1 − e^{−t/τ})"""
    return K * (1 - np.exp(-t / tau))
