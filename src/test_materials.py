"""
Verification tests for semiconductor material models.
"""

import pytest

from src.materials import Semiconductor, Si, SiC
from src.constants import epsilon_0


def test_material_types():
    assert isinstance(Si, Semiconductor)
    assert isinstance(SiC, Semiconductor)


def test_silicon_bandgap():
    assert Si.Eg == pytest.approx(1.12)


def test_sic_bandgap():
    assert SiC.Eg == pytest.approx(3.26)


def test_silicon_permittivity():
    assert Si.epsilon == pytest.approx(
        1.0536483497e-12, rel=1e-6, abs=0
    )


def test_sic_permittivity():
    assert SiC.epsilon == pytest.approx(
        8.6771040565e-13, rel=1e-6, abs=0
    )


@pytest.mark.parametrize("material", [Si, SiC])
def test_permittivity_relationship(material):
    assert material.epsilon == pytest.approx(
        material.epsilon_r * epsilon_0, abs=0
    )


@pytest.mark.parametrize("material", [Si, SiC])
def test_positive_material_properties(material):
    assert material.Eg > 0
    assert material.epsilon_r > 0
    assert material.mu_n > 0
    assert material.mu_p > 0
    assert material.v_sat > 0
    assert material.E_crit > 0
    assert material.k_th > 0
    assert material.Nc_ref > 0
    assert material.Nv_ref > 0
    assert material.T_reference > 0


def test_bandgap_comparison():
    assert SiC.Eg > Si.Eg


def test_critical_field_comparison():
    assert SiC.E_crit > Si.E_crit


def test_thermal_conductivity_comparison():
    assert SiC.k_th > Si.k_th
