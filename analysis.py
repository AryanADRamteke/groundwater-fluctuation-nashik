import pandas as pd

df = pd.read_csv("nashik_groundwater_2016.csv")
print(df.shape)
print(df.head())
print(df.describe())

# classifying each well
df["trend"] = df["fluctuation_m"].apply(lambda x: "Declined" if x > 0 else "Rose")

print(df["trend"].value_counts())

print("Average decline (m):", df["fluctuation_m"].mean().round(2))
print("Max decline (m):", df["fluctuation_m"].max())
print("Max rise (m):", df["fluctuation_m"].min())

# which well had the worst decline
worst = df.loc[df["fluctuation_m"].idxmax()]
print("\nMost critical well:")
print(worst)

import matplotlib.pyplot as plt

plt.figure(figsize=(8,6))
sc = plt.scatter(df["longitude"], df["latitude"], c=df["fluctuation_m"], cmap="RdYlBu_r", s=60, edgecolor="black")
plt.colorbar(sc, label="Fluctuation (m) [Pre - Post monsoon 2016]")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Groundwater Level Fluctuation - Nashik District (2016)")
plt.savefig("station_fluctuation_map.png", dpi=200, bbox_inches="tight")
plt.show()

import numpy as np
from scipy.interpolate import Rbf

# grid over the district extent
grid_x, grid_y = np.mgrid[
    df["longitude"].min():df["longitude"].max():200j,
    df["latitude"].min():df["latitude"].max():200j
]

# IDW-style interpolation using RBF (inverse multiquadric acts similar to IDW)
rbf = Rbf(df["longitude"], df["latitude"], df["fluctuation_m"], function="linear")
grid_z = rbf(grid_x, grid_y)

plt.figure(figsize=(8,6))
plt.contourf(grid_x, grid_y, grid_z, levels=20, cmap="RdYlBu_r")
plt.colorbar(label="Interpolated Fluctuation (m)")
plt.scatter(df["longitude"], df["latitude"], c="black", s=15)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Interpolated Groundwater Fluctuation Surface - Nashik (2016)")
plt.savefig("interpolated_surface.png", dpi=200, bbox_inches="tight")
plt.show()

df.to_csv("nashik_for_qgis.csv", index=False)
print("Saved for QGIS")