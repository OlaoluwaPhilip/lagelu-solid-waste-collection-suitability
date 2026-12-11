# Maps

## Overview

This folder contains the maps produced for the GIS-based site suitability analysis of solid waste collection points in Lagelu Local Government Area, Oyo State.

The maps were produced in ArcGIS Pro and Google Earth Engine. On the criterion suitability maps, scores range from 1 (Very Low suitability) to 5 (Very High suitability).

## Map Index

| No. | Map | File |
|---|---|---|
| 1 | Study Area | `01_study_area.png` |
| 2 | Land Use/Land Cover 2025 | `02_lulc_2025.png` |
| 3 | LULC Suitability | `03_lulc_suitability.png` |
| 4 | Building Footprints and Drainage Network | `04_buildings_drainage.png` |
| 5 | Road Network and Drainage Network | `05_roads_drainage.png` |
| 6 | Road Accessibility Suitability | `06_road_suitability.png` |
| 7 | Drainage Proximity Suitability | `07_drainage_suitability.png` |
| 8 | Population Density Suitability | `08_population_suitability.png` |
| 9 | Building Density Suitability | `09_building_density_suitability.png` |
| 10 | Slope Suitability | `10_slope_suitability.png` |
| 11 | Final Suitability Map | `11_final_suitability.png` |
| 12 | Existing Collection Points | `12_existing_collection_points.png` |

## 1. Study Area

Lagelu Local Government Area within Oyo State and Nigeria.

![Study Area](01_study_area.png)

## 2. Land Use/Land Cover 2025

Random Forest classification of Sentinel-2 imagery in Google Earth Engine, with an Overall Accuracy of 86.07% and Kappa of 0.791. Vegetation covers 70.96% of the LGA and built-up area covers 21.06%.

![LULC 2025](02_lulc_2025.png)

## 3. LULC Suitability

LULC classes reclassified for suitability: Built-up = 5, Bare Land = 3, Vegetation = 2, Water Bodies = 1.

**Weight:** 14.59%

![LULC Suitability](03_lulc_suitability.png)

## 4. Building Footprints and Drainage Network

Distribution of building footprints relative to the drainage network. Buildings are concentrated in the south-western urbanised wards.

![Buildings and Drainage](04_buildings_drainage.png)

## 5. Road Network and Drainage Network

Transportation infrastructure relative to surface drainage. These base layers were used to generate the road and drainage criteria.

![Roads and Drainage](05_roads_drainage.png)

## 6. Road Accessibility Suitability

Euclidean distance from roads, reclassified so that closer to roads means more suitable.

| Distance (m) | 0–100 | 100–300 | 300–700 | 700–1500 | >1500 |
|---|---|---|---|---|---|
| Score | 5 | 4 | 3 | 2 | 1 |

**Weight:** 37.13% (highest)

![Road Accessibility Suitability](06_road_suitability.png)

## 7. Drainage Proximity Suitability

Euclidean distance from drainage channels, reclassified so that farther from drainage means more suitable, to reduce the risk of water contamination.

| Distance (m) | 0–100 | 100–250 | 250–500 | 500–1000 | >1000 |
|---|---|---|---|---|---|
| Score | 1 | 2 | 3 | 4 | 5 |

**Weight:** 6.45%

![Drainage Proximity Suitability](07_drainage_suitability.png)

## 8. Population Density Suitability

WorldPop gridded population reclassified into five quantile classes. Higher population density means higher suitability.

**Weight:** 23.88%

![Population Density Suitability](08_population_suitability.png)

## 9. Building Density Suitability

Kernel Density of building footprints reclassified into five classes. Higher building density means higher suitability.

**Weight:** 14.59%

![Building Density Suitability](09_building_density_suitability.png)

## 10. Slope Suitability

Slope in degrees derived from the SRTM DEM. Gentler slopes are more suitable.

| Slope (°) | 0–5 | 5–10 | 10–15 | 15–20 | >20 |
|---|---|---|---|---|---|
| Score | 5 | 4 | 3 | 2 | 1 |

**Weight:** 3.36% (lowest)

![Slope Suitability](10_slope_suitability.png)

## 11. Final Suitability Map

The composite result of the Weighted Overlay of all six AHP-weighted criteria, classified into five classes: Not Suitable, Marginally Suitable, Moderately Suitable, Highly Suitable and Most Suitable.

Highly and Most Suitable areas are concentrated in the southern and south-western wards, around Monatan/Iyana Church, Olorunda and Lalupon. The central and northern wards are mostly Moderately or Marginally Suitable.

![Final Suitability Map](11_final_suitability.png)

## 12. Existing Collection Points

The 208 existing waste collection points, shown with the road network and drainage system. They are concentrated in the southern wards and along major roads, while the northern wards are sparsely served.

![Existing Collection Points](12_existing_collection_points.png)
