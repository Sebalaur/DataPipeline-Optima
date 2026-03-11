# F1 Race Statistics Data Pipeline

## Overview

This project implements a small data pipeline that processes Formula 1 race data from CSV sources and produces structured JSON statistics.

The pipeline combines race metadata with race results to determine, for each race, the winning driver and the fastest lap. The final output is written as one JSON file per season.

---

## Input Data

The pipeline expects the following input files located in the `source-data/` directory:

* `races.csv`
* `results.csv`

### `races.csv`

Contains race metadata including:

* `raceId`
* `year`
* `round`
* `name`
* `date`
* `time`

### `results.csv`

Contains race result information including:

* `resultId`
* `raceId`
* `driverId`
* `position`
* `fastestLapTime`

---

## Output

The pipeline generates one JSON file per year in the `results/` directory.

Example output file:

```
results/stats_2024.json
```

Example record:

```json
{
  "Race Name": "British Grand Prix",
  "Race Round": 12,
  "Race Datetime": "2024-07-07T14:00:00.000",
  "Race Winning driverId": 1,
  "Race Fastest Lap": "01:28.293"
}
```

Each file contains a list of race statistics for the corresponding season.

---

## How the Pipeline Works

The implementation follows a simple **Extract → Transform → Load** approach.

### Extract

The pipeline loads the input CSV files into pandas DataFrames.

### Transform

The transformation stage performs the following steps:

* determine the winning driver for each race (`position == 1`)
* identify the fastest lap per race
* combine race metadata with result data
* build a formatted race datetime field
* construct the final race statistics structure

### Load

The final dataset is grouped by year and written as JSON files in the `results/` directory.

---

## Running the Pipeline

From the `solution` directory:

```bash
python main.py
```

After execution, the yearly statistics files will be created in the `results/` directory.

---

## Running Tests

The project includes unit tests implemented using **pytest**.

Run the tests with:

```bash
python -m pytest
```

The tests cover the main transformation logic and helper utilities used by the pipeline.

---

## Project Structure

```
datapipeline/
│
├── results/
│
├── solution/
│   ├── tests/
│   │   ├── test_pipeline.py
│   │   └── test_utils.py
│   │
│   ├── main.py
│   ├── pipeline.py
│   ├── utils.py
│   └── README.md
│
├── source-data/
│   ├── races.csv
│   └── results.csv
```

---

## Design Notes

The implementation separates responsibilities across modules to keep the pipeline easy to understand and maintain.

* `main.py` serves as the entry point for running the pipeline
* `pipeline.py` contains the core data transformation logic
* `utils.py` contains helper functions used during processing
* `tests/` contains unit tests validating the main pipeline behaviour

This structure keeps the data transformation logic clear and easier to read, maintain, and test.

---

## Assumptions

The solution makes the following assumptions:

* each race is uniquely identified by `raceId`
* the race winner corresponds to `position == 1`
* fastest lap is determined by the minimum valid `fastestLapTime`
* missing values are represented as `null` in the JSON output

---

## Possible Improvements

If this pipeline were extended for production usage, the following improvements could be considered:

* adding structured logging
* validating input data schemas
* improving error handling for malformed records
* adding configuration for input/output paths
* integrating the pipeline into a CI workflow
---
## Cloud Deployment Considerations

Although this pipeline is implemented as a local Python solution, in a real production environment it would typically be deployed to a cloud platform to allow automated and reliable data processing.

### 1. Data Storage

The source datasets (`races.csv` and `results.csv`) could be stored in a cloud object storage service such as **AWS S3**, **Google Cloud Storage**, or **Azure Blob Storage**.  

Using object storage makes it easy to store incoming data files and allows the pipeline to access them whenever new race data becomes available.

### 2. Pipeline Execution

The pipeline itself could run as a scheduled cloud job. One practical approach would be to package the pipeline into a **Docker container** and run it using a managed compute service such as:

- AWS Batch  
- Google Cloud Run  
- Azure Container Apps  

For smaller workloads, serverless options such as **AWS Lambda** or **Azure Functions** could also be used.

### 3. Workflow Scheduling

To ensure the pipeline runs automatically when new data arrives, a scheduler or orchestration tool could be used. Examples include:

- Apache Airflow  
- AWS EventBridge  
- Google Cloud Scheduler  

This would allow the pipeline to run on a schedule or be triggered whenever new data files are uploaded.

### 4. Output Storage

The generated output files (`stats_{year}.json`) could be written back to cloud storage. These files could then be consumed by downstream systems such as analytics dashboards, APIs, or reporting tools.

### 5. Monitoring and Reliability

In a production setting, monitoring and logging would be important to ensure the pipeline runs reliably. Cloud-native monitoring tools (such as CloudWatch, Azure Monitor, or similar services) could be used to track pipeline execution and detect potential failures.

Retry mechanisms and proper logging would also help make the pipeline easier to debug and maintain.

### 6. Scalability

If the volume of race data increased significantly in the future, the pipeline could be adapted to use distributed data processing tools such as **Apache Spark** to support larger datasets more efficiently.