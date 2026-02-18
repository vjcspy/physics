"""
Unit conversion and dimensional analysis utilities.
"""

# SI base units for reference
SI_UNITS = {
    "length": "m",
    "mass": "kg",
    "time": "s",
    "current": "A",
    "temperature": "K",
    "amount": "mol",
    "luminosity": "cd",
}

# Common conversion factors
CONVERSIONS = {
    "km_to_m": 1e3,
    "cm_to_m": 1e-2,
    "mm_to_m": 1e-3,
    "inch_to_m": 0.0254,
    "ft_to_m": 0.3048,
    "mile_to_m": 1609.344,
    "deg_to_rad": 3.141592653589793 / 180,
    "rpm_to_rad_s": 2 * 3.141592653589793 / 60,
}


def convert(value: float, factor_key: str) -> float:
    """Convert a value using a predefined conversion factor."""
    if factor_key not in CONVERSIONS:
        raise KeyError(f"Unknown conversion: {factor_key}. Available: {list(CONVERSIONS.keys())}")
    return value * CONVERSIONS[factor_key]
