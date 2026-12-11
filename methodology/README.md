# Research Methodology

## Overview

This study applied a GIS-based Multi-Criteria Decision Analysis (GIS-MCDA) framework to identify suitable locations for solid waste collection points in Lagelu Local Government Area, Oyo State.

The methodology combined field survey, remote sensing, spatial analysis and the Analytical Hierarchy Process (AHP). Six criteria were prepared, standardised, weighted and combined to produce a composite suitability map.

## Research Design

The study adopted a mixed-methods design combining quantitative GIS-based spatial analysis with qualitative field validation and stakeholder engagement. The work followed these phases:

1. Field survey and stakeholder engagement.
2. Spatial data acquisition and processing.
3. Criterion preparation and standardisation.
4. AHP weighting.
5. Weighted Overlay and suitability mapping.
6. Evaluation of existing collection points.

## Data Sources

| Data | Source | Application |
|---|---|---|
| Sentinel-2 Surface Reflectance imagery (2025) | ESA Copernicus via Google Earth Engine | Land use/land cover classification |
| Road network | OpenStreetMap | Road accessibility criterion |
| Drainage network | Topographic data / DEM | Drainage proximity criterion |
| Building footprints | Open building footprint data | Building density criterion |
| Gridded population | WorldPop | Population density criterion |
| Digital Elevation Model (30 m) | SRTM | Slope criterion |
| Existing collection points and dumpsites | GPS field survey, OYWMA records | Inventory and evaluation |
| Household and stakeholder data | Questionnaires and interviews | Factors influencing disposal behaviour |

## 1. Field Survey and Stakeholder Engagement

Officials at the Lagelu Local Government Secretariat, Iyana-Offa, and the Oyo State Waste Management Authority (OYWMA) were consulted to validate administrative records of waste collection infrastructure.

Field work involved:

- GPS georeferencing of existing collection points.
- Field verification of illegal dumpsites reported by residents and officials.
- Household questionnaires on disposal practices, distance to collection points and service satisfaction.
- Key-informant engagement with local government and OYWMA staff.

## 2. Land Use/Land Cover Classification

Sentinel-2 Surface Reflectance imagery for 2025 was processed in Google Earth Engine.

- **Algorithm:** Supervised Random Forest classification.
- **Predictor bands:** Blue, Green, Red, Near Infrared, SWIR1 and SWIR2.
- **Classes:** Water Bodies, Built-up Area, Vegetation and Bare Land.
- **Samples:** 520 in total, split 80/20 into 398 training and 122 validation samples.
- **Accuracy:** Overall Accuracy 86.07%, Kappa 0.791.

See the [`gee-scripts`](../gee-scripts/) folder for the script and full accuracy results.

## 3. Criterion Preparation and Standardisation

Six criteria were prepared in ArcGIS Pro and reclassified onto a common 1–5 suitability scale, where 1 means Very Low and 5 means Very High suitability.

### Distance to Roads

Roads from OpenStreetMap were converted into a Euclidean Distance raster. Areas closer to roads are more suitable because they are easier for collection vehicles to service.

| Distance (m) | Suitability | Score |
|---|---|---|
| 0–100 | Very High | 5 |
| 100–300 | High | 4 |
| 300–700 | Moderate | 3 |
| 700–1500 | Low | 2 |
| >1500 | Very Low | 1 |

### Population Density

WorldPop gridded population data was clipped to the LGA boundary and reclassified into five quantile-based classes. Areas with higher population density are more suitable because they generate more waste.

### Land Use/Land Cover

| Class | Suitability | Score |
|---|---|---|
| Built-up Area | Very High | 5 |
| Bare Land | Moderate | 3 |
| Vegetation | Low | 2 |
| Water Bodies | Very Low | 1 |

### Building Density

Building footprints were analysed with Kernel Density and reclassified into five classes. Areas with higher building concentration are more suitable.

### Distance to Drainage

The drainage network was converted into a Euclidean Distance raster. Areas farther from drainage channels are more suitable, to reduce the risk of leachate and surface water pollution.

| Distance (m) | Suitability | Score |
|---|---|---|
| 0–100 | Very Low | 1 |
| 100–250 | Low | 2 |
| 250–500 | Moderate | 3 |
| 500–1000 | High | 4 |
| >1000 | Very High | 5 |

### Slope

Slope in degrees was derived from the SRTM DEM. Gentler slopes are more suitable for vehicle access and runoff control.

| Slope (°) | Suitability | Score |
|---|---|---|
| 0–5 | Very High | 5 |
| 5–10 | High | 4 |
| 10–15 | Moderate | 3 |
| 15–20 | Low | 2 |
| >20 | Very Low | 1 |

## 4. Analytical Hierarchy Process (AHP)

Criterion weights were derived using Saaty's (1980) pairwise comparison method on a 1–9 scale.

### Pairwise Comparison Matrix

| Criterion | Roads | Population | LULC | Building Density | Drainage | Slope |
|---|---|---|---|---|---|---|
| Distance to Roads | 1 | 2 | 3 | 3 | 5 | 7 |
| Population Density | 1/2 | 1 | 2 | 2 | 4 | 6 |
| Land Use/Land Cover | 1/3 | 1/2 | 1 | 1 | 3 | 5 |
| Building Density | 1/3 | 1/2 | 1 | 1 | 3 | 5 |
| Distance to Drainage | 1/5 | 1/4 | 1/3 | 1/3 | 1 | 3 |
| Slope | 1/7 | 1/6 | 1/5 | 1/5 | 1/3 | 1 |

### Derived Weights

| Rank | Criterion | Weight |
|---|---|---|
| 1 | Distance to Roads | 37.13% |
| 2 | Population Density | 23.88% |
| 3 | Land Use/Land Cover | 14.59% |
| 3 | Building Density | 14.59% |
| 5 | Distance to Drainage | 6.45% |
| 6 | Slope | 3.36% |

### Consistency Check

| Measure | Value |
|---|---|
| Maximum Eigenvalue (λmax) | 6.145 |
| Consistency Index (CI) | 0.029 |
| Random Index (RI) | 1.24 |
| Consistency Ratio (CR) | 0.023 |

The CR of 0.023 is well below the 0.10 threshold, confirming that the pairwise judgements were consistent.

### Rationale

- **Roads** ranked highest because accessibility determines both how easily residents can deposit waste and how efficiently trucks can collect it.
- **Population density** ranked second as the main driver of waste generation.
- **LULC and building density** were weighted equally because both describe the built and functional setting of a site.
- **Drainage** was treated as a moderate environmental constraint.
- **Slope** ranked lowest because Lagelu's terrain is mostly gentle, and a surface-level collection point needs far less engineering than a landfill.

To reproduce the weights, run the script in this folder:

    pip install numpy
    python ahp_weights.py

## 5. Weighted Overlay and Suitability Mapping

The six reclassified rasters were combined using the Weighted Overlay tool in ArcGIS Pro:

**Suitability = Σ (Weight × Score)**

The result was classified into five suitability classes:

- Not Suitable
- Marginally Suitable
- Moderately Suitable
- Highly Suitable
- Most Suitable

## 6. Evaluation of Existing Collection Points

The 208 existing collection points were overlaid on the suitability map and the road and drainage networks. This assessed whether current infrastructure is located in suitable areas and identified underserved communities.

## Software and Tools

| Tool | Use |
|---|---|
| Google Earth Engine | Sentinel-2 processing, Random Forest classification, accuracy assessment |
| ArcGIS Pro (Spatial Analyst) | Euclidean Distance, Kernel Density, Slope, Reclassify, Weighted Overlay, map production |
| Python (NumPy) | AHP weight and consistency calculation |
| Microsoft Excel | AHP computation and survey data |
| GPS receiver | Field mapping of collection points and dumpsites |
| Google Earth Pro | Field verification and visual checks |

## Files

| File | Description |
|---|---|
| `ahp_weights.py` | Calculates AHP weights and the Consistency Ratio from the pairwise matrix |
