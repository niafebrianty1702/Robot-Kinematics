import math

import pytest

from diffdrive.kinematics import forward, integrate_pose, inverse, saturate

L = 0.30  # jarak antar-roda (m)


def test_maju_lurus():
    v, w = forward(0.5, 0.5, L)
    assert v == pytest.approx(0.5)
    assert w == pytest.approx(0.0)


def test_putar_di_tempat():
    v, w = forward(-0.15, 0.15, L)
    assert v == pytest.approx(0.0)
    assert w == pytest.approx(1.0)


def test_integrasi_seperempat_lingkaran():
    x = y = th = 0.0
    for _ in range(1000):  # w = pi/2 rad/s selama 1 s
        x, y, th = integrate_pose(x, y, th, 0.0, math.pi / 2, 0.001)
    assert th == pytest.approx(math.pi / 2, abs=1e-6)

def test_inverse_maju_lurus():
    v_left, v_right = inverse(0.5, 0.0, L)
    assert v_left == pytest.approx(0.5)
    assert v_right == pytest.approx(0.5)


def test_inverse_putar_di_tempat():
    v_left, v_right = inverse(0.0, 1.0, L)
    assert v_left == pytest.approx(-0.15)
    assert v_right == pytest.approx(0.15)


def test_inverse_belok_kiri():
    v_left, v_right = inverse(0.4, 0.5, L)
    assert v_left == pytest.approx(0.325)
    assert v_right == pytest.approx(0.475)


def test_inverse_kebalikan_forward():
    v, w = 0.35, -0.8
    v_left, v_right = inverse(v, w, L)
    v2, w2 = forward(v_left, v_right, L)
    assert v2 == pytest.approx(v)
    assert w2 == pytest.approx(w)

def test_saturasi_menjaga_rasio():
    v_left, v_right = saturate(0.5, 1.0, 0.8)
    assert v_right == pytest.approx(0.8)
    assert v_left == pytest.approx(0.4)
    assert v_left / v_right == pytest.approx(0.5)


def test_saturasi_tidak_mengubah_kecepatan_di_bawah_batas():
    v_left, v_right = saturate(0.3, 0.5, 0.8)
    assert v_left == pytest.approx(0.3)
    assert v_right == pytest.approx(0.5)


def test_saturasi_kecepatan_negatif():
    v_left, v_right = saturate(-0.5, 1.0, 0.8)
    assert v_left == pytest.approx(-0.4)
    assert v_right == pytest.approx(0.8)

@pytest.mark.parametrize("v_max", [0, -1, -5])
def test_saturate_rejects_non_positive_v_max(v_max):
    with pytest.raises(ValueError, match="v_max harus lebih besar dari 0"):
        saturate(2.0, 4.0, v_max)

