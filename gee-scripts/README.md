# Google Earth Engine Scripts

## Overview

This folder contains the Google Earth Engine (GEE) script used to produce the 2025 Land Use/Land Cover (LULC) map of Lagelu Local Government Area, Oyo State.

The LULC map serves as one of the six criteria in the GIS-MCDA suitability model for solid waste collection points. It also provides information on the extent of built-up areas, which are the main centres of waste generation.

## Script

| File | Description |
|---|---|
| `lagelu_lulc_2025_random_forest.js` | Sentinel-2 image processing, Random Forest classification, accuracy assessment, area statistics and export |

## Data

- **Imagery:** Sentinel-2 Surface Reflectance (2025).
- **Study area boundary:** Lagelu LGA administrative boundary.
- **Training samples:** 520 samples collected through visual interpretation and digitisation.

## Classification Procedure

### 1. Image Preprocessing

Sentinel-2 Surface Reflectance imagery for 2025 was filtered to the study area, cloud-masked and combined into a median composite.

### 2. Predictor Variables

Six spectral bands were used as predictor variables:

- Blue (B2)
- Green (B3)
- Red (B4)
- Near Infrared (B8)
- Shortwave Infrared 1 (B11)
- Shortwave Infrared 2 (B12)

### 3. Land Cover Classes

Four land use/land cover classes were mapped:

- Water Bodies
- Built-up Area
- Vegetation
- Bare Land

### 4. Training and Validation

The 520 training samples were split as follows:

- 398 samples (80%) for training the classifier.
- 122 samples (20%) for independent accuracy assessment.

### 5. Random Forest Classification

A supervised Random Forest algorithm was applied. It was chosen for its robustness with high-dimensional remote sensing data and its resistance to overfitting compared with conventional maximum-likelihood classifiers.

### 6. Accuracy Assessment

Classification accuracy was evaluated using a confusion matrix, Overall Accuracy, Kappa coefficient, Producer's Accuracy and User's Accuracy.

## Results

### Land Cover Statistics (2025)

| Land Cover | Area (ha) | Area (km²) | Percentage |
|---|---|---|---|
| Vegetation | 28,425.34 | 284.25 | 70.96% |
| Built-up Area | 8,436.49 | 84.36 | 21.06% |
| Bare Land | 3,152.74 | 31.53 | 7.87% |
| Water Bodies | 41.42 | 0.41 | 0.10% |
| Total | 40,055.99 | 400.56 | 100.00% |

### Overall Accuracy

| Metric | Value |
|---|---|
| Overall Accuracy | 86.07% |
| Kappa Coefficient | 0.791 |
| Training Samples | 398 |
| Validation Samples | 122 |

A Kappa coefficient between 0.61 and 0.80 indicates substantial agreement (Landis and Koch, 1977).

### Accuracy by Class

| Class | Producer's Accuracy | User's Accuracy |
|---|---|---|
| Water Bodies | 100.00% | 100.00% |
| Built-up Area | 93.02% | 85.11% |
| Vegetation | 86.54% | 90.00% |
| Bare Land | 41.67% | 50.00% |

Bare land recorded the lowest accuracy, likely because of spectral similarity with exposed surfaces and sparsely vegetated areas during the dry season.

## Use in the Suitability Model

The classified LULC map was reclassified onto a 1–5 suitability scale:

| Class | Suitability | Score | Reason |
|---|---|---|---|
| Built-up Area | Very High | 5 | Main waste-generation centres with existing access infrastructure |
| Bare Land | Moderate | 3 | Space available but may require site preparation |
| Vegetation | Low | 2 | Protects ecological resources |
| Water Bodies | Very Low | 1 | Prevents surface water contamination |

LULC received a weight of 14.59% in the AHP model.

## How to Run the Script

1. Open the [Google Earth Engine Code Editor](https://code.earthengine.google.com/).
2. Upload the Lagelu LGA boundary and training samples as assets.
3. Replace the asset paths at the top of the script with your own.
4. Click **Run**.
5. View the confusion matrix and accuracy results in the **Console** tab.
6. Start the export from the **Tasks** tab.
