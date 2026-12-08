def filter_merged_data(merged_elements_df):
    """Filter and format the merged element and battery performance data

    Args:
        merged_elements_df: A DataFrame containing element properties and battery
            performance values.

    Returns:
        A formatted DataFrame with selected columns, rounded values, combined element
        labels, and unit text removed from display columns.
    """

    merged_filtered = merged_elements_df[
        [
            "battery_type",
            "symbol",
            "name",
            "atomic_mass",
            "density",
            "energy_density_range",
            "cycle_life",
            "typical_voltage",
            "avg_cost"
        ]
    ].copy()

    merged_filtered["Element"] = (
        merged_filtered["symbol"] + " " + "(" + merged_filtered["name"] + ")"
    )

    merged_filtered = merged_filtered[
        [
            "battery_type",
            "Element",
            "atomic_mass",
            "density",
            "energy_density_range",
            "cycle_life",
            "typical_voltage",
            "avg_cost"
        ]
    ]

    ## round big decimal numbers properties for a prettier table
    merged_filtered["atomic_mass"] = merged_filtered["atomic_mass"].round(2)
    merged_filtered["density"] = merged_filtered["density"].round(2)

    merged_filtered.columns = [
        "Battery Type",
        "Element",
        "Atomic Mass (u)",
        "Density (g/cm³)",
        "Energy Density (Wh/kg)",
        "Cycle Life (cycles)",
        "Voltage (V)",
        "Cost ($/kWh)"
    ]


    # Note: the regex=False below tells pandas to treat "V" as a string rather than as a regex pattern.
    # it doesn't rly matter here, but its still good to use

    ## remove the repeated text, its already in the column names
    merged_filtered["Energy Density (Wh/kg)"] = (
        merged_filtered["Energy Density (Wh/kg)"]
        .str.replace("Wh/kg", "", regex=False)
        .str.strip()
    )
    merged_filtered["Voltage (V)"] = (
        merged_filtered["Voltage (V)"]
        .str.replace("V", "", regex=False)
        .str.strip()
    )
    merged_filtered["Cost ($/kWh)"] = (
        merged_filtered["Cost ($/kWh)"]
        .str.replace("~", "", regex=False)
        .str.strip()
    )
    merged_filtered["Cost ($/kWh)"] = (
        merged_filtered["Cost ($/kWh)"]
        .str.replace("/kWh", "", regex=False)
        .str.strip()
    )
    merged_filtered["Cycle Life (cycles)"] = (
        merged_filtered["Cycle Life (cycles)"]
        .str.replace("cycles", "", regex=False)
        .str.strip()
    )

    return merged_filtered
