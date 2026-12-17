"""
Scientific visualization functions for semiconductor properties.
"""

from pathlib import Path
import matplotlib.pyplot as plt

def configure_plot_style():
    """Configure plotting style for scientific visualizations."""

    plt.rcParams.update({
        "figure.figsize": (8, 5),
        "font.size": 11,
        "axes.labelsize": 12,
        "axes.titlesize": 14,
        "legend.fontsize": 10,
        "lines.linewidth": 2,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "savefig.dpi": 300,
        "figure.dpi": 100
    })

def plot_temperature_property(
    results: list[dict],
    property_key: str,
    ylabel: str,
    title: str,
    filename: str,
    output_dir: str | Path,
    log_scale: bool = False
):
    """Plot a semiconductor property as a function of temperature for multiple materials."""

    if not results:
        raise ValueError("No data provided for plotting.")

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    materials = list(dict.fromkeys(result["material"] for result in results))

    fig, ax = plt.subplots()

    for material in materials:
        material_data = [row for row in results if row["material"] == material]
        material_data.sort(key=lambda row: row["temperature_K"])
        temperatures = [row["temperature_K"] for row in material_data]
        values = [row[property_key] for row in material_data]
        ax.plot(temperatures, values, label=material)

    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel(ylabel)
    ax.set_title(title)

    if log_scale:
        ax.set_yscale("log")

    ax.legend()
    ax.grid(True, which="both", alpha=0.3)

    fig.tight_layout()
    output_path = output_dir / filename
    fig.savefig(output_path, dpi=300, bbox_inches="tight")

    print(f"Figure saved: {output_path.name}")
    return fig

def generate_temperature_plots(results: list[dict], output_dir: str | Path, show: bool = True):
    """Generate all temperatue-dependent property plots for the simulation results."""

    configure_plot_style()
    figures = []

    figures.append(plot_temperature_property(
        results=results,
        property_key="ni_cm3",
        ylabel="Intrinsic Carrier Concentration (cm⁻³)",
        title="Intrinsic Carrier Concentration vs Temperature",
        filename="intrinsic_concentration_vs_temperature.png",
        output_dir=output_dir,
        log_scale=True
    ))

    figures.append(plot_temperature_property(
        results=results,
        property_key="Nc_cm3",
        ylabel="Conduction Band DOS (cm⁻³)",
        title="Conduction Band DOS vs. Temperature",
        filename="conduction_band_dos_vs_temperature.png",
        output_dir=output_dir
    ))

    figures.append(plot_temperature_property(
        results=results,
        property_key="Nv_cm3",
        ylabel="Valence Band DOS (cm⁻³)",
        title="Valence Band DOS vs. Temperature",
        filename="valence_band_dos_vs_temperature.png",
        output_dir=output_dir
    ))

    # thermal voltage independent of materials
    # use only first material to avoid duplicate curve
    
    first_material = results[0]["material"]
    thermal_results = [row for row in results if row["material"] == first_material]

    thermal_fig = plot_temperature_property(
        results=thermal_results,
        property_key="thermal_voltage_V",
        ylabel="Thermal Voltage (V)",
        title="Thermal Voltage vs. Temperature",
        filename="thermal_voltage_vs_temperature.png",
        output_dir=output_dir
    )

    thermal_fig.axes[0].legend().remove()

    thermal_fig.savefig(Path(output_dir), dpi=300, bbox_inches="tight") # thermal voltage vs temp png
    figures.append(thermal_fig)

    if show:
        plt.show()

    for fig in figures:
        plt.close(fig)