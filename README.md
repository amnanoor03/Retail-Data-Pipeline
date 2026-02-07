# Retail Data Analytics Pipeline

A robust ETL pipeline designed to handle messy retail data, optimize storage via Parquet, and automate loading into a PostgreSQL database.

## Technical Architecture
* **Extract:** Ingests raw sales data from CSV format.
* **Transform:** * Handles missing `customer_id` by assigning 'UNKNOWN_CUSTOMER'.
  * Imputes missing sales `amount` using the mean (average) of existing data.
* **Load:** * Converts data to **Parquet** for high-performance columnar storage.
  * Ingests cleaned data into a **PostgreSQL** database running in Docker.

## Tech Stack
- **Language:** Python
- **Libraries:** Pandas, Psycopg2, PyArrow
- **Database:** PostgreSQL (Docker)
- **Format:** Parquet