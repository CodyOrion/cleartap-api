# ClearTap API

A REST API created to aid in the daily management and recording of municipal water treatment facilities. Allows for management of multiple plants, daily water measurements, recorded timestamps, partial reading updates, input validation, and persistent database storage.

## Installation
Install project dependencies:

```bash
uv sync
```

Copy `.env.example` to `.env` and configure your
database credentials.

Start PostgreSQL:

```bash
docker compose up -d
```

Initialize the database tables:

```bash
uv run python -c "from app.models import Base; from app.database import engine; Base.metadata.create_all(engine)"
```

Start the API:

```bash
uv run fastapi dev app/main.py
```

Interactive API documentation is available at:
http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /plants | Create a plant |
| GET | /plants/{plant_id} | Retrieve a plant |
| GET | /plants/{plant_id}/readings/{reading_date} | Retrieve daily readings |
| PATCH | /plants/{plant_id}/readings/{reading_date} | Create or update readings |
| DELETE | /plants/{plant_id}/readings/{reading_date} | Delete daily readings |

## Testing

Create a dedicated test database (first-time setup):

```bash
docker compose exec db psql -U waterplant -d waterplant -c "CREATE DATABASE waterplant_test;"
```

Run integration tests:

```bash
uv run pytest -v
```