"""Robustness and invariant tests for angles and links."""
from __future__ import annotations

import math
import pytest

from src.invariants import angle_difference, link_invariant, wrap_angle


def test_wrap_angle_boundaries():
    """بررسی بازه اصلی [-pi, pi) و مقادیر مرزی."""
    assert wrap_angle(0.0) == pytest.approx(0.0, abs=1e-12)
    assert wrap_angle(math.pi) == pytest.approx(-math.pi, abs=1e-12)
    assert wrap_angle(-math.pi) == pytest.approx(-math.pi, abs=1e-12)
    assert wrap_angle(3.0 * math.pi) == pytest.approx(-math.pi, abs=1e-12)
    assert wrap_angle(-3.0 * math.pi) == pytest.approx(-math.pi, abs=1e-12)


def test_link_invariant_basic():
    """بررسی رابطه Theta_ij = wrap(phi_j - phi_i - A_ij)."""
    phi_i = 0.0
    phi_j = math.pi / 2.0
    a_ij = 0.0

    actual = link_invariant(phi_i, phi_j, a_ij)
    assert actual == pytest.approx(math.pi / 2.0, abs=1e-12)


def test_angle_difference():
    """بررسی تفاضل زاویه‌ها."""
    assert angle_difference(0.0, 0.0) == pytest.approx(0.0, abs=1e-12)
    assert angle_difference(math.pi, 0.0) == pytest.approx(-math.pi, abs=1e-12)
