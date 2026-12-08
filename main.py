## ToDos ##
# Load the dataset into df

# make properties df
#     Filter the elements: Lithium (Li), Lead (Pb), Nickel (Ni), Cobalt (Co), Iron (Fe)
#     Extract properties: symbol, name, atomic_mass, density

# battery performance df
#     Create a dictionary (like a table) to store our metrics: ranges for energy density, cycle life, nominal voltage, and appx. cost

# We then want to merge these 2 datasets on the element symbol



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


def load_dataset() -> pd.DataFrame:
    data_path = Path(__file__).parent / "data" / "periodic_table.json"
    with data_path.open("r", encoding="utf-8") as data_file:
        resp_dict = json.load(data_file)

    ## should look like this:
    #       symbol       name  atomic_mass  density
    # 0      H   Hydrogen     1.008000  0.08988
    # 1     He     Helium     4.002602  0.17860
    # 2     Li    Lithium     6.940000  0.53400
    # 3     Be  Beryllium     9.012183  1.85000
    # 4      B      Boron    10.810000  2.08000

    return pd.DataFrame(resp_dict["elements"])




if __name__ == "__main__":
    print("Starting...")
    # pull_data_from_source()



    # Load the dataset into df
    df = load_dataset()
    print(df[["symbol", "name", "atomic_mass", "density"]].head())
