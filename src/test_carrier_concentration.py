"""
Numerical verification of semiconductor carrier
concentration and temperature-dependent properties.
"""

import pytest

from src.materials import Si, SiC

from src.carrier_concentration import (
    thermal_voltage,
    conduction_band_dos,
    valence_band_dos,
    intrinsic_carrier_concentration
)


@pytest.mark.parametrize(
    "temperature, expected",
    [
        (300, 0.025852),
        (600, 0.051704),
        (900, 0.077556)
    ]
)
def test_thermal_voltage(temperature, expected):
    assert thermal_voltage(temperature) == pytest.approx(
        expected, rel=1e-5, abs=0
    )


@pytest.mark.parametrize("material", [Si, SiC])
def test_conduction_dos_reference(material):
    assert conduction_band_dos(
        material, 300
    ) == pytest.approx(material.Nc_ref)


@pytest.mark.parametrize("material", [Si, SiC])
def test_valence_dos_reference(material):
    assert valence_band_dos(
        material, 300
    ) == pytest.approx(material.Nv_ref)


@pytest.mark.parametrize("material", [Si, SiC])
def test_conduction_dos_temperature_scaling(material):
    ratio = (
        conduction_band_dos(material, 600)
        / conduction_band_dos(material, 300)
    )

    assert ratio == pytest.approx(2 ** 1.5)


@pytest.mark.parametrize("material", [Si, SiC])
def test_valence_dos_temperature_scaling(material):
    ratio = (
        valence_band_dos(material, 600)
        / valence_band_dos(material, 300)
    )

    assert ratio == pytest.approx(2 ** 1.5)


@pytest.mark.parametrize(
    "material, temperature, expected",
    [
        (Si, 300, 6.6759e9),
        (SiC, 300, 8.0529e-9),
        (Si, 600, 9.5466e14),
        (SiC, 600, 1.1192e6)
    ]
)
def test_intrinsic_carrier_concentration(
    material, temperature, expected
):
    calculated = intrinsic_carrier_concentration(
        material, temperature
    )

    assert calculated == pytest.approx(
        expected, rel=1e-4, abs=0
    )


@pytest.mark.parametrize("material", [Si, SiC])
def test_intrinsic_concentration_increases(material):
    ni_300 = intrinsic_carrier_concentration(material, 300)
    ni_600 = intrinsic_carrier_concentration(material, 600)
    ni_900 = intrinsic_carrier_concentration(material, 900)

    assert 0 < ni_300 < ni_600 < ni_900


@pytest.mark.parametrize("temperature", [300, 600, 900])
def test_intrinsic_concentration_comparison(temperature):
    ni_si = intrinsic_carrier_concentration(Si, temperature)
    ni_sic = intrinsic_carrier_concentration(SiC, temperature)

    assert ni_si > ni_sic


def test_thermal_voltage_linearity():
    assert thermal_voltage(600) == pytest.approx(
        2 * thermal_voltage(300)
    )


@pytest.mark.parametrize(
    "temperature",
    [0, -100, float("nan"), float("inf"), float("-inf")]
)
def test_invalid_temperature(temperature):
    with pytest.raises(ValueError):
        thermal_voltage(temperature)

    with pytest.raises(ValueError):
        conduction_band_dos(Si, temperature)

    with pytest.raises(ValueError):
        valence_band_dos(Si, temperature)

    with pytest.raises(ValueError):
        intrinsic_carrier_concentration(Si, temperature)
