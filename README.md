# JSONPlaceholder ETL Pipeline

## Project Overview

This project implements an end-to-end ETL pipeline using the JSONPlaceholder REST API.

The pipeline extracts posts and users, validates and transforms the data, enriches posts with user information, and loads the processed records into PostgreSQL.

## Architecture

JSONPlaceholder API → Python Extraction → Data Transformation → PostgreSQL

## Technology Stack

- Python
- REST API
- Requests
- SQLAlchemy
- PostgreSQL
- JSONB
- Pytest
- pgAdmin 4

## Project Structure

```text
SeniorDataEngineerTechTask/
│
├── evidence/
│   └── evidence.txt
│
├── etl_pipeline/
│   ├── __init__.py
│   ├── api_client.py
│   ├── config.py
│   ├── transform_data.py
│   ├── load_to_database.py
│   ├── main.py
│   └── requirements.txt
│
├── sql/
│   ├── schema_setup.sql
│   ├── sample_queries.sql
│   └── sample_queries_answers.md
│
├── test/
│   ├── __init__.py
│   ├── test_api_client.py
│   ├── test_transform_data.py
│   └── test_load_to_database.py
│
├── .env
├── .gitignore
└── README.md
```

## ETL Process

### 1. Extraction

- Extract posts from `/posts`.
- Extract users from `/users`.
- Validate API responses and required fields.
- Handle HTTP and JSON parsing errors.

### 2. Transformation

- Validate incoming records.
- Preserve nested user address and company information.
- Calculate post body length.
- Calculate total post length, including title.
- Classify posts:
  - `lengthy`: Body length greater than 150 characters.
  - `concise`: Body length of 150 characters or less.
- Enrich posts with user name, username, and email using userId.

### 3. Loading

- Load users into `teja_users`.
- Load enriched posts into `teja_posts`.
- Store nested user objects using PostgreSQL JSONB.
- Use PostgreSQL UPSERT to support repeatable execution.
- Use a database transaction to maintain consistency.

## Database Configuration

Create a PostgreSQL database named:

`SeniorDataEngineerTechTask`

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=SeniorDataEngineerTechTask
DB_USER=postgres
DB_PASSWORD=your_password
```

Never commit the `.env` file.

## Installation

Install the project dependencies:

```bash
pip install -r etl_pipeline/requirements.txt
```

Execute `sql/schema_setup.sql` in pgAdmin to create the required tables.

## Run the Pipeline

From the project root:

```bash
python -m etl_pipeline.main
```

## Run Unit Tests

```bash
pytest -v
```

## SQL Analysis

The project includes three analytical queries:

1. Top five users with the longest individual post bodies.
2. Average post length for those five users, including titles.
3. Weekday with the highest number of lengthy posts, using post IDs as day offsets from the Unix epoch.

Refer to `sql/sample_queries.sql` and `sql/sample_queries_answers.md`.

## Key Results

- 100 posts extracted and processed.
- 10 users extracted and processed.
- 62 lengthy posts.
- 38 concise posts.
- Wednesday had the highest number of lengthy posts, with 12.

## Testing

Unit tests cover API extraction, data transformation, and database loading.

See `_evidence/evidence.txt` for execution evidence and final test results.
