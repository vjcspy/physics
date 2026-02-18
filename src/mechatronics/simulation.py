"""
Simulation utilities — ODE solvers, state-space simulation.
"""
import numpy as np
from scipy.integrate import solve_ivp


def simulate_state_space(A, B, x0, u_func, t_span, t_eval=None):
    """
    Simulate a continuous-time state-space system: ẋ = Ax + Bu.

    Args:
        A: state matrix (n×n)
        B: input matrix (n×m)
        x0: initial state (n,)
        u_func: callable u(t) → input vector (m,)
        t_span: (t_start, t_end)
        t_eval: time points for output

    Returns:
        scipy OdeResult
    """
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)

    def dynamics(t, x):
        u = np.asarray(u_func(t), dtype=float)
        return A @ x + B @ u

    return solve_ivp(dynamics, t_span, x0, t_eval=t_eval, dense_output=True)
