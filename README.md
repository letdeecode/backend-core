# Backend Core

A Python backend service built with FastAPI and Pydantic, providing a foundation for extensible REST API development.

## Features

- HTTP routing and application health endpoints
- Structured JSON responses
- Event ingestion and request body validation
- Automatic validation error responses
- Interactive OpenAPI documentation

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Server status |
| GET | `/health` | Application health status |
| GET | `/info` | Application metadata |
| POST | `/events` | Validate and acknowledge an event |

## Technology stack

Python, FastAPI, Pydantic, Uvicorn, uv.

## Getting started

With Python and [uv](https://docs.astral.sh/uv/) installed, run:

```bash
uv run --with "fastapi[standard]" fastapi dev main.py
```

Interactive API documentation is available at [localhost:8000/docs](http://127.0.0.1:8000/docs).

## Example request

```bash
curl -X POST http://127.0.0.1:8000/events \
  -H 'Content-Type: application/json' \
  -d '{"name":"Security Alert","description":"Motion detected","priority":3}'
```

Response (HTTP 200):

```json
{"message":"Event received"}
```

The event schema requires a name, description and integer priority. Missing required fields and inputs that cannot be validated against the schema return HTTP 422.

## Development roadmap

- [x] HTTP routing and application endpoints
- [x] Event request validation
- [ ] Business logic and event processing
- [ ] CRUD operations
- [ ] Automated testing
- [ ] PostgreSQL, SQLAlchemy and Alembic
- [ ] Authentication and authorization
- [ ] Application security and logging
- [ ] Containerization and cloud deployment

Event persistence is not yet implemented.
