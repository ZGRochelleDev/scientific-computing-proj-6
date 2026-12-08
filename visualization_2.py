""" Battery Trade-offs: Cost vs. Cycle Life:

This chart highlights the real-world engineering trade-offs between upfront cost, lifespan, and energy density across battery chemistries.

It explains why no single chemistry dominates every application—showing why LFP excels in low-cost longevity, NMC/NCA leads in high-energy-density uses, and lead-acid remains viable for budget, short-cycle roles.
"""


import re
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def range_midpoint(text):
    """Extract numbers from a range string and return their midpoint."""
    nums = [
        float(number.replace(",", ""))
        for number in re.findall(r"[\d,]+(?:\.\d+)?", str(text))
    ]
    return sum(nums) / len(nums)


def plot_battery_tradeoffs(merged_filtered):
    """Plot cost, cycle life, and energy density as a bubble chart.

    Args:
        merged_filtered: Formatted element and battery DataFrame.

    Saves:
        output/battery-tradeoffs-bubble.png
    """
    plot_df = merged_filtered[merged_filtered["Battery Type"] != "Lithium"].copy()
    plot_df["avg_cost"] = plot_df["Cost ($/kWh)"].apply(range_midpoint)
    plot_df["avg_cycles"] = plot_df["Cycle Life (cycles)"].apply(range_midpoint)
    plot_df["avg_energy"] = plot_df["Energy Density (Wh/kg)"].apply(range_midpoint)

    colors = {
        "Li-Ion (LFP)": "tab:orange",
        "Li-Ion (LCO)": "tab:orange",
        "Li-Ion (NMC/NCA)": "tab:orange",
        "Lead-Acid": "tab:gray"
    }

    offsets = {
        "Li-Ion (LFP)": (24, 0),
        "Li-Ion (LCO)": (-20, -42),
        "Li-Ion (NMC/NCA)": (30, 0),
        "Lead-Acid": (14, 0)
    }

    fig, axis = plt.subplots(figsize=(12, 7))
    scale = 12

    ## draw one labeled bubble for each battery type using midpoint values
    for _, row in plot_df.iterrows():
        b_type = row["Battery Type"]
        symbol = row["Element"].split()[0]

        axis.scatter(
            row["avg_cost"],
            row["avg_cycles"],
            s=row["avg_energy"] * scale,
            color=colors[b_type],
            alpha=0.75,
            edgecolors="black",
            linewidth=1.2,
            zorder=3
        )
        axis.annotate(
            f"{symbol} ({b_type.replace('Li-Ion ', '').strip('()')})\n"
            f"({row['avg_energy']:.0f} Wh/kg)",
            (row["avg_cost"], row["avg_cycles"]),
            xytext=offsets[b_type],
            textcoords="offset points",
            fontsize=11,
            fontweight="bold",
            va="center"
        )

    axis.set_title(
        "Battery Trade-offs: Cost vs. Cycle Life (Bubble Size = Energy Density)",
        fontsize=16,
        pad=12
    )
    axis.set_xlabel("Average Cost ($/kWh)", fontsize=13)
    axis.set_ylabel("Average Cycle Life (cycles)", fontsize=13)
    axis.set_xlim(50, 265)
    axis.set_ylim(0, 4100)
    axis.grid(True, alpha=0.3, zorder=0)

    color_handles = [
        Line2D([0], [0], marker="o", color="w", label="Li-ion cathodes", markerfacecolor="tab:orange", markersize=10, markeredgecolor="black"),
        Line2D([0], [0], marker="o", color="w", label="Lead-acid", markerfacecolor="tab:gray", markersize=10, markeredgecolor="black")
    ]
    axis.legend(handles=color_handles, loc="upper right", fontsize=11, frameon=True)

    fig.tight_layout()
    output_path = Path(__file__).parent / "output" / "battery-tradeoffs-bubble.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
