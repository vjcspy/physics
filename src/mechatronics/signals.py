"""
Signal processing utilities — FFT wrappers, filtering.
"""
import numpy as np


def fft_spectrum(signal: np.ndarray, dt: float) -> tuple[np.ndarray, np.ndarray]:
    """
    Compute single-sided amplitude spectrum.

    Returns:
        freqs: frequency axis (Hz)
        amplitude: single-sided amplitude
    """
    n = len(signal)
    yf = np.fft.rfft(signal)
    freqs = np.fft.rfftfreq(n, d=dt)
    amplitude = 2.0 / n * np.abs(yf)
    return freqs, amplitude


def generate_sine(freq: float, duration: float, fs: float, amplitude: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """Generate a sine wave. Returns (t, signal)."""
    t = np.arange(0, duration, 1.0 / fs)
    signal = amplitude * np.sin(2 * np.pi * freq * t)
    return t, signal
