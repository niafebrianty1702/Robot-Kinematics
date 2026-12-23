"""Odometri dari tick encoder."""

import math


def odometry_from_ticks(
    ticks_l: int,
    ticks_r: int,
    ticks_per_rev: int,
    wheel_radius: float,
    wheel_base: float,
) -> tuple[float, float]:
    """Pertambahan tick -> jarak tempuh (m) dan perubahan arah (rad)."""
    if ticks_per_rev <= 0 or wheel_radius <= 0 or wheel_base <= 0:
        raise ValueError("parameter robot harus lebih dari 0")
    meter_per_tick = 2.0 * math.pi * wheel_radius / ticks_per_rev
    d_left = ticks_l * meter_per_tick
    d_right = ticks_r * meter_per_tick
    return (d_left + d_right) / 2.0, (d_right - d_left) / wheel_base
