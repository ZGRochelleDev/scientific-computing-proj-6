## scientific-computing-proj-6 ##
The Chemistry Behind Batteries

## outline goals ##
We will investigate how different chemical elements and their properties affect battery performance.

We can compare battery technologies such as lithium ion, lead acid, and nickel metal hydride based on their chemical composition, energy density, weight, and lifespan.

We'll use graphs and tables to demonstrate why different materials are used in different types of batteries.

This relates to Lecture 07's discussion on how we can use Python to work with chemical elements and pandas.

## Types to investigate ##
lithium ion
lead acid
nickel metal hydride

## Elements ##
Lithium (Li)
Lead (Pb)
Nickel (Ni)

If we want to add Li-ion cathodes:
	Cobalt (Co)
	Iron (Fe)


## attributes to investigate ##
chemical composition
energy density
weight
lifespan


import requests
import pandas as pd

url = "https://raw.githubusercontent.com/Bowserinator/Periodic-Table-JSON/master/PeriodicTableJSON.json"
resp_dict = requests.get(url).json()
df = pd.DataFrame(resp_dict["elements"])
print(df[["symbol", "name", "atomic_mass", "density"]].head())
