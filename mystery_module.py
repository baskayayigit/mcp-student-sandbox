import math
from typing import Optional, Tuple


def solve_quadratic(a: float, b: float, c: float) -> Optional[Tuple[float, float]]:
    if a == 0:
        raise ValueError("a must not be zero")

    discriminant = b**2 - 4 * a * c
    if discriminant < 0:
        return None

    sqrt_discriminant = math.sqrt(discriminant)
    denominator = 2 * a
    return (
        (-b + sqrt_discriminant) / denominator,
        (-b - sqrt_discriminant) / denominator,
    )
