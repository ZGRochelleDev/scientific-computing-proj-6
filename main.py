## ToDos ##
# 1. Load the dataset into df - [complete]

# 2. make properties df - [complete]
#     Filter the elements: Lithium (Li), Lead (Pb), Nickel (Ni), Cobalt (Co), Iron (Fe)
#     Extract properties: symbol, name, atomic_mass, density

# 3. battery performance df - [complete]
#     Create a dictionary (like a table) to store our metrics: ranges for energy density,
#     cycle life, nominal voltage, and appx. cost

# 4. We then want to merge these 2 datasets on the element symbol - [complete]

# 5. Create pretty visualizations of our merged data - [in progress]


import json
import pandas as pd
import requests
from pathlib import Path


def pull_data_from_source():
    url = "https://raw.githubusercontent.com/Bowserinator/Periodic-Table-JSON/master/PeriodicTableJSON.json"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    resp_dict = response.json()
    data_path = Path(__file__).parent / "data" / "periodic_table.json"
    data_path.parent.mkdir(parents=True, exist_ok=True)
    with data_path.open("w", encoding="utf-8") as data_file:
        json.dump(resp_dict, data_file, indent=2)


def load_json(file_path: Path) -> dict:
    with file_path.open("r", encoding="utf-8") as json_file:
        return json.load(json_file)


if __name__ == "__main__":
    print("Starting...")

    ## load in the 2 necessary datasets
    data_path = Path(__file__).parent / "data" / "periodic_table.json"
    performance_path = Path(__file__).parent / "data" / "battery-performance.json"
    resp_dict = load_json(data_path)
    performance_dict = load_json(performance_path)


    ## should look like this:
    #       symbol       name  atomic_mass  density
    # 0      H   Hydrogen     1.008000  0.08988
    # 1     He     Helium     4.002602  0.17860
    # 2     Li    Lithium     6.940000  0.53400
    # 3     Be  Beryllium     9.012183  1.85000
    # 4      B      Boron    10.810000  2.08000
    properties_df = pd.DataFrame(resp_dict["elements"])

    ## filter the dataset
    properties_filtered = properties_df[properties_df["name"].isin(["Lithium", "Lead", "Nickel", "Cobalt", "Iron"])]

    ## extract the relevant columns
    properties_filtered = properties_filtered[["symbol", "name", "atomic_mass", "density", "electronegativity_pauling"]]

    ## should look like this:
    #        symbol     name  atomic_mass  density  electronegativity_pauling
    # 2      Li  Lithium     6.940000    0.534                       0.98
    # 25     Fe     Iron    55.845200    7.874                       1.83
    # 26     Co   Cobalt    58.933194    8.900                       1.88
    # 27     Ni   Nickel    58.693440    8.908                       1.91
    # 81     Pb     Lead   207.210000   11.340                       1.87
    # print(properties_filtered)


    ## create the battery performance df
    # ranges for energy density, cycle life, nominal voltage, and appx. cost
    performance_df = pd.DataFrame.from_dict(performance_dict, orient="index")
    performance_df = performance_df.reset_index(names="symbol")
    # print(performance_df)

    # note: for diff col names, you can use (left_on='user_id', right_on='id')
    merged_elements_df = pd.merge(properties_filtered, performance_df, on='symbol', how='inner')

    ## ToDos
    # 1. We need to filter columns to include/exclude dupes - [complete]
    # 2. Round up the numbers with large decimal places - [complete]
    # 3. rename columns to something that makes sense, is more descriptive - [complete]

    merged_filtered = merged_elements_df[["name_x", "symbol", "atomic_mass", "density", "energy_density_range", "cycle_life", "typical_voltage", "avg_cost"]].copy()

    merged_filtered["atomic_mass"] = merged_filtered["atomic_mass"].round(2)
    merged_filtered["density"] = merged_filtered["density"].round(2)

    merged_filtered.columns = ["Battery Type", "Element", "Atomic Mass (u)", "Density (g/cm³)", "Energy Density (Wh/kg)", "Cycle Life", "Voltage", "Cost"]

    print(merged_filtered)

    ## Plotting visualization

