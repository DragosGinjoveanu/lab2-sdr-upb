# Recommendation System — World War II Aircraft (Lab 2)

## 1. Domain and Dataset Description
This project utilizes a dataset obtained from Kaggle containing technical and historical specifications for **338 military aircraft models** operated by major belligerent powers during World War II (e.g., France, Japan, USA, United Kingdom, Germany).

The dataset contains 15 total attributes (operational roles, manufacturers, crew sizes, speed, dimensions, etc.).

## 2. Registered Catalog Properties in Recombee
To define the catalog schema in Recombee via the API (using the official Python SDK), the following 9 properties were defined and submitted:

| Property Name | Recombee Data Type | Description |
| :--- | :--- | :--- |
| **PrimaryRole** | `string` | Primary operational role of the aircraft (e.g., *Medium Bomber*, *Seaplane*, *Fighter*) |
| **Manufacturer** | `string` | Manufacturing company / aircraft builder |
| **Country** | `string` | Country of origin |
| **Number** | `int` | Total number of units produced or series number |
| **ActiveSince** | `int` | Year the aircraft entered active military service |
| **LastBuilt** | `int` | Final year of production |
| **Retired** | `int` | Year the aircraft was retired from active service |
| **State** | `string` | Operational status (e.g., *Retired*) |
| **Crew** | `int` | Number of onboard crew members |

> **Note:** The unique identifier column (`Name`) is intentionally omitted from the catalog properties because Recombee natively manages item identifiers under the `itemId` key during item ingestion.

---

# Item Ingestion — Recombee Catalog (Lab 3)

## 1. Data Cleaning & Preprocessing
To ensure successful ingestion via the Recombee API, data from `ww2aircraft.csv` was processed programmatically:
* **Unique ID Mapping (`itemId`):** The `Name` column was mapped to Recombee's native `itemId`. Special characters and spaces that cause URL routing issues were sanitized by replacing slashes (`/`) and spaces (` `) with dashes (`-`).
* **Missing Value Handling (NaNs):** String fields (`PrimaryRole`, `Manufacturer`, `Country`, `State`) were filled with `"Unknown"`, and numeric fields (`Number`, `ActiveSince`, `LastBuilt`, `Retired`, `Crew`) were defaulted to `0` to prevent API payload validation errors.

## 2. Batch Execution & Optimization
Rather than issuing individual HTTP requests per record, items were transmitted using Recombee’s **Batch processing API** (`Batch` request containing `SetItemValues` calls with `cascadeCreate=True`):
* **Batch Size:** 100 items per batch payload for optimized throughput.
* **Status:** All **338 aircraft items** were successfully uploaded and populated into the Recombee catalog with complete property mappings.

## 3. How to Run Lab 3 Ingestion
Execute the ingestion script from the `lab03` directory:
```bash
python recombee_items.py
