# Urban Mobility Analytics
## Optimising Taxi Demand, Revenue and Operational Efficiency Using NYC TLC Trip Records

## 1. Project Overview

This project analyses New York City Yellow Taxi trip records using MongoDB Atlas and MongoDB Charts to identify patterns in taxi demand, revenue generation, geographic distribution and route performance.

The objective is to derive meaningful business insights from taxi trip data and identify opportunities for better fleet allocation, revenue optimisation and operational planning.

The project uses a sample of **150,000 cleaned taxi trip records** covering August, September and October 2026, along with the NYC Taxi Zone Lookup dataset.

## 2. Project Objectives

The project aims to:

- Identify peak taxi demand hours and weekday versus weekend travel patterns.
- Analyse monthly taxi revenue and fare trends across trip-distance categories.
- Identify the most frequently used pickup zones, drop-off zones and taxi routes.
- Develop an interactive dashboard to communicate the findings.
- Translate data analysis into practical business recommendations for taxi operators.

## 3. Dataset Description

The project uses NYC Yellow Taxi Trip Records published by the New York City Taxi and Limousine Commission (TLC).

**Datasets used:**

| Dataset | Description |
|---|---|
| August 2026 Yellow Taxi Records | Monthly taxi trip records |
| September 2026 Yellow Taxi Records | Monthly taxi trip records |
| October 2026 Yellow Taxi Records | Monthly taxi trip records |
| Taxi Zone Lookup | Maps location IDs to boroughs and taxi zones |

**Dataset size:**

- August: 50,000 records
- September: 50,000 records
- October: 50,000 records
- Taxi Zone Lookup: 265 records
- Total taxi trip records: 150,000

The taxi trip records were cleaned and prepared before being imported into MongoDB Atlas.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and preprocessing |
| MongoDB Atlas | Cloud database and data storage |
| MongoDB Aggregation Framework | Data analysis and query execution |
| MongoDB Charts | Interactive dashboard creation |
| Microsoft Excel | Dataset inspection and validation |
| GitHub | Project version control and documentation |

## 5. Database Structure

**Database:** `NYC_Taxi_Analytics`

**Collections:**

1. `yellow_taxi_trips` – Contains the cleaned taxi trip records.
2. `taxi_zone_lookup` – Contains taxi location IDs, boroughs and zone names.
3. `borough_operational_summary` – Contains borough-level aggregated results.
4. `hourly_speed_summary` – Contains average taxi speed by pickup hour.
5. `distance_duration_summary` – Contains average trip duration by distance category.

The three summary collections were generated through MongoDB aggregation pipelines.

## 6. Analytical Sections

### Section 1 – Demand & Trip Pattern Analysis

**Queries included:**

1. Trips by Hour
2. Weekday vs Weekend Trip Analysis

**Key findings:**

- Evening hours, particularly 18:00, 20:00 and 21:00, recorded high trip volumes.
- Saturday recorded the highest number of trips among the days of the week.
- Weekday trips accounted for 103,650 records, while weekend trips accounted for 46,350 records.

### Section 2 – Revenue & Fare Analysis

**Queries included:**

3. Monthly Taxi Revenue
4. Fare by Distance Category

**Key findings:**

- September recorded the highest total recorded revenue among the three monthly samples.
- September revenue was approximately $1.60 million.
- Average fares generally increased with trip distance.
- Short-distance trips (0–2 miles) represented the largest distance category by trip count.

### Section 3 – Geographic & Route Analysis

**Queries included:**

5. Top 10 Taxi Pickup Zones
6. Top 10 Taxi Drop-off Zones
7. Top 10 Most Frequently Travelled Taxi Routes

**Key findings:**

- Manhattan accounted for the majority of recorded taxi trips.
- JFK Airport was among the leading pickup locations.
- Frequently travelled routes were concentrated around Manhattan.
- Short intra-Manhattan journeys featured prominently among the most common routes.

## 7. MongoDB Charts Dashboard

An interactive dashboard was developed using MongoDB Charts.

The dashboard contains 16 visualisations organised around four analytical themes:

- Demand and Trip Patterns
- Revenue and Fare Analysis
- Geographic and Route Analysis
- Operational Efficiency

The dashboard includes hourly trip distribution, weekday comparisons, revenue trends, payment-type distribution, pickup and drop-off zones, frequently travelled routes and operational performance indicators.

## 8. Methodology

The project followed these major stages:

1. Dataset collection from NYC TLC.
2. Dataset inspection and cleaning using Python.
3. Preparation of cleaned CSV files.
4. Importing the taxi trip records and zone lookup data into MongoDB Atlas.
5. Executing MongoDB aggregation queries.
6. Generating summary collections where required.
7. Creating visualisations using MongoDB Charts.
8. Interpreting analytical results and identifying business insights.

## 9. Limitations

- The analysis uses a sample of 50,000 records per month rather than the complete monthly NYC taxi population.
- Monthly revenue figures represent the selected samples and should not be interpreted as total citywide monthly revenue.
- Some trip records contain unusual distances and durations that may affect averages.
- Taxi location IDs are used for geographic analysis, with the zone lookup collection providing the corresponding borough and zone information.
- Recorded `total_amount` is used as the primary revenue measure. Reconciliation with individual fare components revealed discrepancies in some records.

## 10. Business Implications

The analysis can help taxi operators:

- Allocate vehicles according to hourly demand patterns.
- Improve fleet availability during high-demand periods.
- Understand revenue differences across trip-distance categories.
- Identify important pickup and drop-off locations.
- Prioritise frequently travelled routes.
- Use geographic and operational insights to support fleet planning.

## 11. Conclusion

This project demonstrates how MongoDB Atlas, aggregation pipelines and interactive visualisation tools can be used to analyse large-scale urban mobility datasets.

By combining demand, revenue and geographic analysis, the project provides a data-driven foundation for understanding taxi operations and identifying opportunities for improved business performance.

## 12. Data Source

**New York City Taxi and Limousine Commission (NYC TLC)**

Official website: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

The datasets used in this project are sourced from the NYC TLC Trip Record Data repository.

---

**Project:** Urban Mobility Analytics  
**Domain:** Business Data Management and Analytics  
**Database:** MongoDB Atlas  
**Visualisation:** MongoDB Charts