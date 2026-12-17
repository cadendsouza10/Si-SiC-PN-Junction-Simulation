"""
Verification tests for universal physical constants.
"""

import math
import pytest

from src.constants import (
    q,
    k_B,
    k_B_eV,
    epsilon_0,
    epsilon_0_SI,
    h,
    hbar,
    m_0,
    T_ref,
    CM_TO_M,
    M_TO_CM,
    EV_TO_J,
    J_TO_EV
)


def test_elementary_charge():
    assert q == pytest.approx(
        1.602176634e-19, rel=1e-10, abs=0
    )


def test_boltzmann_constant():
    assert k_B == pytest.approx(
        1.380649e-23, rel=1e-10, abs=0
    )


def test_boltzmann_constant_ev():
    assert k_B_eV == pytest.approx(
        8.617333262e-5, rel=1e-8, abs=0
    )


def test_vacuum_permittivity():
    assert epsilon_0 == pytest.approx(
        8.8541878128e-14, rel=1e-8, abs=0
    )


def test_permittivity_conversion():
    assert epsilon_0 == pytest.approx(
        epsilon_0_SI / 100, abs=0
    )


def test_planck_constant():
    assert h == pytest.approx(
        6.62607015e-34, rel=1e-10, abs=0
    )


def test_reduced_planck_constant():
    assert hbar == pytest.approx(
        h / (2 * math.pi), abs=0
    )


def test_electron_mass():
    assert m_0 == pytest.approx(
        9.1093837e-31, rel=1e-8, abs=0
    )


def test_reference_temperature():
    assert T_ref == 300.0


def test_length_conversion():
    assert CM_TO_M == 0.01
    assert M_TO_CM == 100
    assert CM_TO_M * M_TO_CM == pytest.approx(1.0)


def test_energy_conversion():
    assert EV_TO_J == q
    assert EV_TO_J * J_TO_EV == pytest.approx(1.0)
