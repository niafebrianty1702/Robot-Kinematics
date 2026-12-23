import math

import pytest

from diffdrive.odometry import odometry_from_ticks


def test_maju_satu_putaran():
    d, dtheta = odometry_from_ticks(360, 360, 360, 0.05, 0.30)
    assert d == pytest.approx(2 * math.pi * 0.05)
    assert dtheta == pytest.approx(0.0)


def test_putar_di_tempat():
    d, dtheta = odometry_from_ticks(-360, 360, 360, 0.05, 0.30)
    assert d == pytest.approx(0.0)
    assert dtheta == pytest.approx(4 * math.pi * 0.05 / 0.30)


def test_parameter_tidak_valid():
    with pytest.raises(ValueError):
        odometry_from_ticks(1, 1, 0, 0.05, 0.30)
