""" Element Density vs. Battery Energy Density:

This chart illustrates how the physical density of a battery's core chemical element influences its gravimetric energy density, contrasting lightweight lithium with heavy lead.

It also shows how swapping transition-metal cathodes (iron, cobalt, and nickel) allows engineers to tune lithium-ion energy storage even among elements with similar densities.
"""


from pathlib import Path
import matplotlib.pyplot as plt


def plot_element_properties(merged_filtered):
    """Plot element density against battery energy-density ranges

    Args:
        merged_filtered: A formatted DataFrame containing density, element labels,
            battery types, and energy-density ranges.

    Returns:
        Nothing, just saves the visualization to: output/element-properties-vs-performance.png
    """

    plot_df = merged_filtered.copy()

    energy_parts = plot_df["Energy Density (Wh/kg)"].str.split("-", expand=True)
    energy_low = energy_parts[0].astype(float)
    energy_high = energy_parts[1].astype(float)
    plot_df["Energy Density Midpoint"] = (energy_low + energy_high) / 2

    plot_labels = {
        "Li (Lithium)": "Li (Li-Ion, Overall)",
        "Fe (Iron)": "Fe (LFP)",
        "Co (Cobalt)": "Co (LCO)",
        "Ni (Nickel)": "Ni (NMC/NCA)",
        "Pb (Lead)": "Pb (Lead-Acid)"
    }

    group_colors = {
        "Li (Lithium)": "tab:blue",
        "Fe (Iron)": "tab:orange",
        "Co (Cobalt)": "tab:orange",
        "Ni (Nickel)": "tab:orange",
        "Pb (Lead)": "tab:gray"
    }

    fig, axis = plt.subplots(figsize=(12, 7))

    ## plot each element once with its midpoint and energy density range
    for element, group in plot_df.groupby("Element", sort=False):
        x_value = float(group["Density (g/cm³)"].iloc[0])
        midpoint = float(group["Energy Density Midpoint"].iloc[0])
        low = float(energy_low.loc[group.index].iloc[0])
        high = float(energy_high.loc[group.index].iloc[0])

        axis.errorbar(
            [x_value],
            [midpoint],
            yerr=[[midpoint - low], [high - midpoint]],
            fmt="o",
            markersize=10,
            linewidth=2,
            capsize=5,
            color=group_colors[element],
            ecolor=group_colors[element],
            label=(
                "Li-ion cathodes"
                if element in ("Fe (Iron)", "Co (Cobalt)", "Ni (Nickel)")
                else ("Lithium" if element == "Li (Lithium)" else "Lead-acid")
            )
        )

        ## annotate each element with its label, adjust the offset so its not on top of the point
        row = group.iloc[0]
        axis.annotate(
            plot_labels[element],
            (row["Density (g/cm³)"], row["Energy Density Midpoint"]),
            xytext=(
                18 if element in ("Li (Lithium)", "Ni (Nickel)", "Co (Cobalt)", "Fe (Iron)") else -8,
                20 if element == "Pb (Lead)" else (14 if element == "Ni (Nickel)" else 10),
            ),
            textcoords="offset points",
            ha="left",
            fontsize=12,
            fontweight="bold"
        )

    axis.set_xlabel("Density (g/cm³)", fontsize=14)
    axis.set_ylabel("Energy Density (Wh/kg)", fontsize=14)
    axis.set_title("Element Density vs. Battery Energy Density", fontsize=18)
    axis.tick_params(axis="both", labelsize=12)
    axis.set_xlim(0, 12.5)
    axis.set_ylim(0, 310)
    axis.grid(True, alpha=0.3)

    ## remove the duplicate legend labels so each battery group appears once
    handles, labels = axis.get_legend_handles_labels()
    unique = dict(zip(labels, handles))
    axis.legend(unique.values(), unique.keys(), fontsize=12)

    fig.tight_layout()
    output_path = Path(__file__).parent / "output" / "element-properties-vs-performance.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
