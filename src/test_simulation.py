"""
Verification tests for the simulation framework
and CSV data export.
"""

import csv
import pytest

from src.materials import Si, SiC

from src.simulation import (
    temperature_sweep,
    export_csv
)


@pytest.fixture
def results():
    return temperature_sweep(
        materials=[Si, SiC],
        T_min=300,
        T_max=900,
        num_points=601
    )


def test_total_data_points(results):
    assert len(results) == 1202


def test_dataset_columns(results):
    expected_columns = {
        "material",
        "temperature_K",
        "thermal_voltage_V",
        "Nc_cm3",
        "Nv_cm3",
        "ni_cm3"
    }

    for row in results:
        assert set(row.keys()) == expected_columns


def test_material_distribution(results):
    silicon_rows = [
        row for row in results
        if row["material"] == Si.name
    ]

    sic_rows = [
        row for row in results
        if row["material"] == SiC.name
    ]

    assert len(silicon_rows) == 601
    assert len(sic_rows) == 601


@pytest.mark.parametrize("material", [Si, SiC])
def test_temperature_boundaries(results, material):
    temperatures = [
        row["temperature_K"]
        for row in results
        if row["material"] == material.name
    ]

    assert min(temperatures) == pytest.approx(300)
    assert max(temperatures) == pytest.approx(900)


@pytest.mark.parametrize("material", [Si, SiC])
def test_temperature_increment(results, material):
    temperatures = [
        row["temperature_K"]
        for row in results
        if row["material"] == material.name
    ]

    for i in range(len(temperatures) - 1):
        increment = temperatures[i + 1] - temperatures[i]

        assert increment == pytest.approx(1.0)


def test_positive_simulation_results(results):
    for row in results:
        assert row["temperature_K"] > 0
        assert row["thermal_voltage_V"] > 0
        assert row["Nc_cm3"] > 0
        assert row["Nv_cm3"] > 0
        assert row["ni_cm3"] > 0


def test_single_material_simulation():
    results = temperature_sweep(
        materials=[Si],
        T_min=300,
        T_max=600,
        num_points=301
    )

    assert len(results) == 301

    assert all(
        row["material"] == Si.name
        for row in results
    )


@pytest.mark.parametrize(
    "T_min, T_max, num_points",
    [
        (0, 900, 601),
        (-100, 900, 601),
        (900, 300, 601),
        (300, 300, 601),
        (300, 900, 1),
        (300, 900, 0),
        (float("nan"), 900, 601),
        (300, float("inf"), 601)
    ]
)
def test_invalid_simulation_inputs(
    T_min, T_max, num_points
):
    with pytest.raises(ValueError):
        temperature_sweep(
            materials=[Si, SiC],
            T_min=T_min,
            T_max=T_max,
            num_points=num_points
        )


def test_empty_material_list():
    with pytest.raises(ValueError):
        temperature_sweep(materials=[])


def test_csv_export(results, tmp_path):
    output_path = tmp_path / "test_results.csv"

    export_csv(results, output_path)

    assert output_path.exists()

    with output_path.open(
        "r", encoding="utf-8", newline=""
    ) as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == 1202

    assert rows[0]["material"] == Si.name
    assert float(rows[0]["temperature_K"]) == 300

    assert float(rows[0]["ni_cm3"]) == pytest.approx(
        results[0]["ni_cm3"], abs=0
    )

    assert rows[-1]["material"] == SiC.name
    assert float(rows[-1]["temperature_K"]) == 900


def test_empty_csv_export(tmp_path):
    with pytest.raises(ValueError):
        export_csv([], tmp_path / "empty.csv")
