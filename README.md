# Backend Core

A foundational Python backend engineering project built with FastAPI and Pydantic. The application is developed incrementally to practice independent implementation, debugging, testing, and maintainable API design.

**Current phase:** Backend engineering fundamentals — request handling and validation (Milestone B).

## Current functionality

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Return server status |
| GET | `/health` | Return a basic application health response |
| GET | `/info` | Return application name, version and environment |
| POST | `/events` | Accept and validate an event request body, then acknowledge receipt |

The event model requires `name` and `description` (strings), and `priority` (integer). Pydantic validates incoming data before the request handler runs. The endpoint does not yet process or persist events.

## Run locally

Requires Python and [uv](https://docs.astral.sh/uv/).

From the repository directory, run:

```bash
uv run --with "fastapi[standard]" fastapi dev main.py
```

Open [Swagger UI](http://127.0.0.1:8000/docs) to exercise the endpoints.

Example request:

```bash
curl -X POST http://127.0.0.1:8000/events \
  -H 'Content-Type: application/json' \
  -d '{"name":"Security Alert","description":"Motion detected","priority":3}'
```

Expected response (HTTP 200):

```json
{"message":"Event received"}
```

## Verified learning progress

| Ticket | Milestone | Status |
| --- | --- | --- |
| BE-001 | HTTP server initialization | Complete |
| BE-002 | HTTP routing | Complete |
| BE-003 | HTTP request methods | Complete |
| BE-R006 | Independent reconstruction of basic FastAPI server | Demonstrated |
| BE-005 | Application information endpoint | Approved |
| BE-004 | Pydantic request body validation | Approved with guidance; independent reconstruction pending |
| BE-006 | Accessing and processing validated request data | Next |

Manual development checks previously demonstrated:

- Application startup and successful server restart.
- HTTP 200 responses from the four application endpoints.
- Undefined route returns a not-found response.
- Valid event body returns the expected acknowledgment.
- Non-convertible integer input (`"high"`) for priority returns HTTP 422.
- Missing priority field returns a validation error.
- Resolved a local port conflict and corrected indentation issues during development.

These are recorded manual checks from the learning sessions, not automated test results.

## Roadmap

- [x] A — HTTP server and routing
- [ ] B — Request handling and Pydantic (validation implemented; processing and reinforcement next)
- [ ] C — Business logic and application state
- [ ] D — CRUD and automated testing
- [ ] E — PostgreSQL and SQL
- [ ] F — SQLAlchemy
- [ ] G — Alembic migrations
- [ ] H — Authentication and authorization
- [ ] I — Architecture, security and reliability
- [ ] J — Production engineering and deployment

Progression is based on demonstrated competence, not deadlines. Backend Core remains the foundational learning project; after completing it, the established backend will serve as the basis for Backend Cyber Core, a proposed cybersecurity SOC incident management platform. Applied AI and specialized SOC agents are future extensions, not current functionality.

## Next assignment

**BE-006 — Access and process validated request data.** Learn to use the fields of the Event object inside the POST request handler. No database, event persistence, authentication or automated tests have been implemented yet.
