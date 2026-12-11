# GIS-Based Site Suitability Analysis for Solid Waste Collection Points in Lagelu Local Government Area, Oyo State

## Project Overview

This research applies Geographic Information Systems (GIS), Remote Sensing and Multi-Criteria Decision Analysis (MCDA) to identify suitable locations for solid waste collection points in Lagelu Local Government Area, Oyo State, Nigeria.

In Lagelu LGA, collection points have largely been sited based on administrative convenience rather than scientific spatial planning. This has led to poor accessibility, environmental concerns and inefficient service delivery. The study provides a transparent, evidence-based framework for planning neighbourhood waste collection infrastructure.

The analysis integrates Sentinel-2 satellite imagery, road and drainage networks, building footprints, gridded population data, a digital elevation model, GPS field survey data and stakeholder engagement.

## Study Area

The research focuses on Lagelu Local Government Area, on the peri-urban fringe of Ibadan Metropolis, Oyo State, southwestern Nigeria. The LGA has its headquarters at Iyana-Offa and comprises 14 administrative wards:

- Aroje
- Ejioku
- Ikereku
- Iyana-Offa I
- Iyana-Offa II
- Lagun
- Lalupon I
- Lalupon II
- Lalupon III
- Odo-Ona Elewe
- Olode
- Olunde
- Sooko
- Temidire

**Geographical extent:** Approximately 7°20′N–7°35′N and 3°45′E–4°00′E.

## Research Objectives

The study aims to:

1. Identify, integrate and analyse the spatial, environmental, infrastructural and socio-economic factors influencing the siting of solid waste collection points in Lagelu LGA.
2. Develop a GIS-based MCDA model by integrating standardised spatial criteria using the Analytical Hierarchy Process (AHP) and Weighted Overlay Analysis to produce a suitability map for solid waste collection points.
3. Identify and recommend suitable locations for solid waste collection points to support evidence-based planning and decision-making in Lagelu LGA.

## Data Sources

The research employed:

- Sentinel-2 Surface Reflectance satellite imagery (2025).
- OpenStreetMap road network data.
- Drainage network data.
- Building footprint datasets.
- WorldPop gridded population data.
- Shuttle Radar Topography Mission (SRTM) Digital Elevation Model.
- GPS field survey of existing collection points and illegal dumpsites.
- Oyo State Waste Management Authority (OYWMA) records.
- Household questionnaires and key-informant interviews.

## Methodology

### 1. Field Survey and Stakeholder Engagement

Officials at the Lagelu Local Government Secretariat and OYWMA were consulted to validate existing records of waste collection infrastructure.

Existing collection points and illegal dumpsites were georeferenced and verified in the field using GPS. Household questionnaires were administered to understand disposal practices and barriers to using formal collection services.

### 2. Land Use/Land Cover Classification

Sentinel-2 Surface Reflectance imagery for 2025 was processed in Google Earth Engine.

A supervised Random Forest classification algorithm was applied using six spectral bands (Blue, Green, Red, NIR, SWIR1 and SWIR2) to map four classes: Water Bodies, Built-up Area, Vegetation and Bare Land.

A total of 520 training samples were split 80/20, giving 398 for training and 122 for validation. Accuracy was evaluated using a confusion matrix, Overall Accuracy and the Kappa coefficient.

### 3. Criterion Preparation and Standardisation

Six suitability criteria were prepared in ArcGIS Pro:

- Distance to roads (Euclidean Distance).
- Population density (WorldPop).
- Land use/land cover.
- Building density (Kernel Density).
- Distance to drainage (Euclidean Distance).
- Slope (derived from SRTM DEM).

Each criterion was reclassified onto a common 1–5 suitability scale, where 1 means Very Low and 5 means Very High suitability.

### 4. Analytical Hierarchy Process (AHP) Weighting

Criterion weights were derived using Saaty's pairwise comparison method.

The consistency of the pairwise judgements was checked using the Consistency Ratio (CR). The resulting CR of 0.023 falls well below the 0.10 threshold, confirming that the judgements were consistent.

### 5. Weighted Overlay and Suitability Mapping

The weighted criteria were combined using the Weighted Overlay tool in ArcGIS Pro.

The output was classified into five suitability levels:

- Not Suitable
- Marginally Suitable
- Moderately Suitable
- Highly Suitable
- Most Suitable

### 6. Evaluation of Existing Collection Points

Existing collection points were overlaid on the suitability map. This assessed how well current infrastructure aligns with suitable locations and identified underserved areas.

## Key Findings

### Land Use/Land Cover (2025)

Vegetation remains the dominant land cover, but built-up land is expanding along the Lagelu–Iwo Road corridor.

| Land Cover | Area (km²) | Percentage |
|---|---|---|
| Vegetation | 284.25 | 70.96% |
| Built-up Area | 84.36 | 21.06% |
| Bare Land | 31.53 | 7.87% |
| Water Bodies | 0.41 | 0.10% |

### Classification Accuracy

The classification achieved an Overall Accuracy of 86.07% with a Kappa coefficient of 0.791, indicating substantial agreement.

### Criterion Weights

| Criterion | Weight |
|---|---|
| Distance to Roads | 37.13% |
| Population Density | 23.88% |
| Land Use/Land Cover | 14.59% |
| Building Density | 14.59% |
| Distance to Drainage | 6.45% |
| Slope | 3.36% |

Road accessibility and population density together accounted for over 61% of the model weight.

### Suitability Distribution

- Highly Suitable and Most Suitable areas are concentrated in the southern and south-western parts of the LGA, around Monatan/Iyana Church, Olorunda and Lalupon.
- Central and northern areas are mostly Moderately Suitable or Marginally Suitable because of lower accessibility and settlement density.

### Existing Collection Points

- 208 existing collection points were mapped across the LGA.
- They are concentrated in the southern wards and along major roads, while the northern wards are sparsely served.
- Several existing points are appropriately located, but some sit in less suitable areas, while rapidly developing communities remain underserved.

### Field Observations

- Peri-urban households cited distance to the nearest collection point as the main barrier to using formal services.
- Affordability, awareness, enforcement and service reliability also influenced disposal behaviour.
- Overflow at some formal collection points showed that servicing frequency is a problem alongside siting.

## Tools and Technologies

- Google Earth Engine
- ArcGIS Pro (Spatial Analyst)
- Geographic Information Systems (GIS)
- Remote Sensing
- Sentinel-2 Satellite Imagery
- Random Forest Classification
- Euclidean Distance Analysis
- Kernel Density Estimation
- Analytical Hierarchy Process (AHP)
- Weighted Overlay Analysis
- GPS Field Survey

## Project Outputs

The research generated geospatial and analytical outputs, including:

- 2025 LULC map and accuracy assessment.
- Road accessibility suitability map.
- Drainage proximity suitability map.
- Population density suitability map.
- Building density suitability map.
- Slope suitability map.
- LULC suitability map.
- AHP pairwise comparison matrix and criterion weights.
- Composite suitability map for solid waste collection points.
- Map of existing collection points.
- Inventory of existing collection points and illegal dumpsites.

## Research Significance

The study shifts the use of GIS-MCDA in Nigeria from the commonly studied problem of landfill siting to the less-researched planning of neighbourhood waste collection points.

Its findings provide spatial information that can support the Oyo State Waste Management Authority and Lagelu Local Government in improving service coverage, operational efficiency, environmental sustainability and equitable waste management. The framework can also be replicated in other Local Government Areas.

## Research Document

**Title:** GIS-Based Site Suitability Analysis for Solid Waste Collection Points in Lagelu Local Government Area, Oyo State.

**Degree:** M.Sc. Geographic Information System.

**Institution:** University of Ibadan.

**Department:** Geography.

**Supervisor:** Dr. A.A. Areola.

**Date:** April 2026.

**Thesis Author:** Adegboyega, Israel Oluwafemi.

## Repository Purpose

This repository serves as a geospatial research documentation and portfolio space for the methods, analytical workflows, maps and findings associated with the Lagelu LGA solid waste collection point suitability study.

*Geospatial intelligence for evidence-based waste management and sustainable urban planning.*
