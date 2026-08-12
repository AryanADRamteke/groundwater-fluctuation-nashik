# Groundwater Level Fluctuation Analysis — Nashik District, Maharashtra

## Objective
Analyze pre-monsoon vs post-monsoon groundwater level fluctuation across 
Nashik district using CGWB monitoring well data, identify critical zones 
using spatial interpolation, and visualize results in QGIS.

## Data
- Source: Central Ground Water Board (CGWB), India
- 77 monitoring wells, Nashik district, Maharashtra
- Period: Pre-monsoon (May 2016) and Post-monsoon (Nov 2016)

## Methodology
1. Data cleaning and fluctuation calculation (Python, pandas)
2. Spatial interpolation (RBF/IDW) to generate a fluctuation surface (scipy)
3. Final map styling and export (QGIS)

## Key Findings
- 75 of 77 wells (97%) showed water level decline
- Average decline: 6.13 m
- Most critical well: W07298 (Bore Well) — declined 42.9 m 
  (45.0 m → 2.1 m below ground level)

## Outputs
- `outputs/station_fluctuation_map.png` — station-wise fluctuation
- `outputs/interpolated_surface.png` — interpolated fluctuation surface
- `outputs/nashik_gw_map.png` — final QGIS map with basemap

## Visualizations

![Station Fluctuation Map](outputs/station_fluctuation_map.png)

![Interpolated Surface](outputs/interpolated_surface.png)

![Final QGIS Map](outputs/nashik_gw_map.png)

## Tools
Python (pandas, scipy, matplotlib), QGIS
