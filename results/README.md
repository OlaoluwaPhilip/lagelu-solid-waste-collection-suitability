# Research Results and Findings

## Overview

This section presents the key results of the GIS-based site suitability analysis for solid waste collection points in Lagelu Local Government Area, Oyo State. The findings are organised according to the three research objectives.

## Objective 1: Factors Influencing the Siting of Collection Points

### Existing Formal and Semi-Formal Collection Points

Field verification, OYWMA records and stakeholder input identified the following formal and semi-formal collection points:

| No. | Location | Type |
|---|---|---|
| 1 | Ejioku, by Anglican Church junction | Roadside collection point |
| 2 | Lalupon central market | Market collection point |
| 3 | Iyana Akada, opposite the Eye Specialist Hospital | Roadside collection point |
| 4 | Iyana Oja market | Market collection point |
| 5 | Iyana Oja, before Iwo Road junction | Skip-type communal bin |
| 6 | Akobo, close to the bridge | Roadside collection point |
| 7 | Akobo-Ojurin, by the market median | Median collection point |
| 8 | Olorunda Market | Shop-allocated drums |
| 9 | Iwo Road bus terminal | Fixed bin installation |

Several formal points, especially at Iyana Akada and the Iyana Oja skip, were overflowing with waste. This shows that capacity and servicing frequency are problems alongside siting.

### Illegal and Informal Dumpsites

Field verification confirmed informal dumpsites:

- Near the Oyo State Housing Corporation.
- Near the Nigeria Gas Company installation.
- Along multiple peri-urban roadsides, mostly in bush or farmland-adjacent areas with no nearby formal collection point.

### Factors Influencing Disposal Behaviour

- **Distance and accessibility:** Peri-urban households most often cited distance to the nearest collection point as the main barrier.
- **Affordability:** Lower-income households are more likely to use informal disposal where formal collection is fee-based.
- **Awareness and enforcement:** Respondents showed limited awareness of the health effects of illegal dumping and perceived weak enforcement in peri-urban wards.
- **Service reliability:** Overflow and irregular clearing at formal points discouraged consistent use.

Door-to-door collection works reasonably well in the urbanised core, while the peri-urban and rural fringe relies heavily on roadside and bush dumping. This divide cannot be explained by distance alone.

## Objective 2: GIS-MCDA Suitability Model

### Land Use/Land Cover 2025

| Land Cover | Area (km²) | Percentage |
|---|---|---|
| Vegetation | 284.25 | 70.96% |
| Built-up Area | 84.36 | 21.06% |
| Bare Land | 31.53 | 7.87% |
| Water Bodies | 0.41 | 0.10% |

The classification achieved an Overall Accuracy of 86.07% and a Kappa coefficient of 0.791. Lagelu remains mostly vegetated, but built-up land is expanding along the Lagelu–Iwo Road corridor.

![LULC 2025](../maps/02_lulc_2025.png)

### Criterion Weights

| Rank | Criterion | Weight |
|---|---|---|
| 1 | Distance to Roads | 37.13% |
| 2 | Population Density | 23.88% |
| 3 | Land Use/Land Cover | 14.59% |
| 3 | Building Density | 14.59% |
| 5 | Distance to Drainage | 6.45% |
| 6 | Slope | 3.36% |

**Consistency Ratio:** 0.023, which is below the 0.10 threshold.

Road accessibility and population density together account for over 61% of the model weight. This reflects that a collection point must be easy for residents to reach and for collection vehicles to service.

### Criterion Patterns

- **Road accessibility:** Very high suitability along major transport corridors and established settlements, declining towards peripheral agricultural areas.
- **Population density:** Highest along the Lagelu–Iwo Road corridor and around market nodes such as Lalupon and Iyana Oja.
- **Building density:** Highest along the Lagelu–Iwo Road corridor and around Lalupon, Ejioku and Olorunda.
- **Drainage proximity:** Low suitability next to drainage channels, increasing with distance.
- **Slope:** Most of the LGA is gentle to moderate, so slope has little influence on the final result.

## Objective 3: Suitable Locations for Collection Points

### Final Suitability Map

![Final Suitability Map](../maps/11_final_suitability.png)

| Suitability Class | Location |
|---|---|
| Most Suitable and Highly Suitable | Southern and south-western wards: Monatan/Iyana Church, Olorunda 1 and 2, Lalupon 1 and 3, extending towards the boundaries with Ibadan North-East, Ibadan North and Egbeda LGAs |
| Moderately Suitable and Marginally Suitable | Central and northern wards: Oyede 1–4, Ore 1 and 2, and parts of Iyana Offa |
| Not Suitable | Isolated pockets with poor accessibility, low settlement density or environmental constraints |

The southern areas score highest because they combine dense residential development, high building density, good road access and compatible land use. The northern wards are mostly rural, with dispersed settlements and limited road connectivity. They meet environmental criteria but have lower accessibility and demand.

### Existing Collection Points

![Existing Collection Points](../maps/12_existing_collection_points.png)

- **208** existing collection points were mapped across the LGA.
- Most are concentrated in the southern and south-western wards and along major roads.
- The northern wards, including Oyede 1–4 and parts of Iyana Offa, are sparsely served.
- Most points are at reasonable distances from drainage channels, but a few near drainage corridors need environmental assessment.
- The current pattern developed with settlement expansion rather than through planned siting, so some growing communities remain underserved.

## Recommendations

1. The Oyo State Waste Management Authority should adopt GIS-based suitability analysis as standard practice for planning collection points.
2. New collection points should be prioritised in rapidly growing communities, particularly Monatan/Iyana Church, Olorunda and Lalupon.
3. Existing collection points close to drainage channels should be assessed and relocated where necessary.
4. Road, drainage, building and population datasets should be updated regularly.
5. Urban growth should be monitored with remote sensing and GIS so that infrastructure keeps pace with settlement expansion.
6. Local governments across Oyo State should establish GIS databases to support environmental planning and service delivery.

## Limitations

- Some datasets may not capture the most recent development in fast-growing communities.
- Population estimates came from gridded WorldPop data rather than recent census data. The source data also had a NoData gap over sparsely populated agricultural land.
- AHP weighting involves expert judgement.
- Vehicle route optimisation, scheduling and cost analysis were outside the scope of the study.

## Suggestions for Further Research

- Integrate waste generation modelling with suitability analysis.
- Develop GIS-based vehicle routing models for collection.
- Use real-time GPS tracking of collection vehicles.
- Evaluate the cost of relocating existing collection points.
- Apply machine learning to improve suitability prediction.
- Assess future infrastructure needs under different urban growth scenarios.
- Extend the framework to other Local Government Areas for comparison.
