# Backend Developer Technical Assessment

A data pipeline built with 3 Docker services: Flask mock server, FastAPI ingestion pipeline, and PostgreSQL database.

## Architecture

```
Flask API (port 5000) → FastAPI Pipeline (port 8000) → PostgreSQL (port 5432)
```

- **Flask** — Serves mock customer data from a JSON file
- **FastAPI** — Ingests data from Flask and stores it in PostgreSQL
- **PostgreSQL** — Persistent database storage

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (must be running)
- Git

## Project Structure

```
backend-assessment/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/
│   │   └── customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models/
    │   └── customer.py
    ├── services/
    │   └── ingestion.py
    ├── Dockerfile
    └── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/DilR7/backend-assessment.git
cd backend-assessment
```

### 2. Start all services

```bash
docker compose up --build -d
```

### 3. Verify all services are running

```bash
docker compose ps
```

All 3 containers should show status **Up**:

- `backend-assessment-postgres-1`
- `backend-assessment-mock-server-1`
- `backend-assessment-pipeline-service-1`

---

## API Endpoints

### Flask Mock Server (port 5000)

| Method | Endpoint                         | Description                 |
| ------ | -------------------------------- | --------------------------- |
| GET    | `/api/health`                    | Health check                |
| GET    | `/api/customers?page=1&limit=10` | Paginated list of customers |
| GET    | `/api/customers/{id}`            | Single customer by ID       |

### FastAPI Pipeline Service (port 8000)

| Method | Endpoint                         | Description                                          |
| ------ | -------------------------------- | ---------------------------------------------------- |
| GET    | `/api/health`                    | Health check                                         |
| POST   | `/api/ingest`                    | Fetch all data from Flask and upsert into PostgreSQL |
| GET    | `/api/customers?page=1&limit=10` | Paginated customers from database                    |
| GET    | `/api/customers/{id}`            | Single customer from database                        |

---

## Testing

### Test Flask mock server

```bash
curl "http://localhost:5000/api/customers?page=1&limit=5"
```

### Ingest data into PostgreSQL

```bash
curl -X POST http://localhost:8000/api/ingest
```

Expected response:

```json
{"message":"Successfully ingested 20 customers."}
```

### Get customers from FastAPI (after ingesting)

```bash
curl "http://localhost:8000/api/customers?page=1&limit=5"
```

### Get a single customer

```bash
curl http://localhost:8000/api/customers/CUST001
```

> **Windows users:** Use `curl.exe` instead of `curl` in PowerShell.

---

## Stopping Services

```bash
docker compose down
```

To also remove the database volume:

```bash
docker compose down -v
```

---

## Environment Variables

| Variable       | Default                                                    | Description                  |
| -------------- | ---------------------------------------------------------- | ---------------------------- |
| `DATABASE_URL` | `postgresql://postgres:password@postgres:5432/customer_db` | PostgreSQL connection string |
