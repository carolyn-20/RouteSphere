# RouteSphere — Logistics Management Platform

A full-stack educational logistics/fleet/shipment platform with a Next.js frontend, Express business API, FastAPI tracking/route services, PostgreSQL, Redis, Docker Compose, tests and API docs.

## Features
- Dashboard with operational KPIs and recent shipments
- Shipments: create, search/filter, view, status updates, delivery proof
- Drivers and fleet vehicles: CRUD, availability and assignment
- Warehouse: inventory/receiving/picking workflow
- Dispatch: assign a driver and vehicle to a shipment
- Tracking: simulated GPS ingestion, event history, latest position, ETA
- Route planning: stop ordering and distance/time estimates (heuristic)
- Maintenance records
- Analytics summaries
- Role-aware demo login (dispatcher, driver, warehouse, customer, admin)
- Express REST API, FastAPI tracking/route services, Postgres, Redis
- Docker Compose, tests, OpenAPI and Postman collection

> Educational project. External maps, real GPS feeds, email/SMS and carrier integrations are simulated. Route calculations use a transparent heuristic, not a commercial routing engine. Do not use for real shipments without a security, privacy and reliability review.

## Quick start (Docker)
1. Install Docker Desktop and start it.
2. Copy `.env.example` to `.env`.
3. From project root run `docker compose up --build`.
4. Open frontend: http://localhost:3000
5. Express API: http://localhost:4000/api/health (Swagger docs: http://localhost:4000/docs)
6. Tracking service: http://localhost:8000/health and docs at http://localhost:8000/docs

Demo login: `admin@routesphere.local` / `routesphere123` (also choose other roles on the login screen; this is demo-only auth).

## Local development
### API
```bash
cd services/api
npm install
npm run dev
```
### Tracking service
```bash
cd services/tracking
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
### Frontend
```bash
cd apps/web
npm install
npm run dev
```
Set API URLs in environment if not using Docker. The Express service runs with in-memory demo data if no Postgres connection is configured; PostgreSQL is used in Docker Compose for persistence infrastructure, with the schema provided in `database/schema.sql`.

## Testing
```bash
cd services/api && npm install && npm test
cd services/tracking && pip install -r requirements.txt && pytest
```

## Architecture
- `apps/web`: Next.js App Router UI
- `services/api`: Express business APIs and demo data store
- `services/tracking`: FastAPI GPS ingestion, latest location and route heuristic
- `database/schema.sql`: relational schema and indexes
- `infra`: Docker and CI

## Demo workflow
1. Sign in as Dispatcher.
2. Create a shipment on Shipments.
3. Dispatch it by selecting an available driver/vehicle.
4. Use Tracking to simulate GPS updates.
5. Advance shipment status and complete delivery with proof.
6. View operational metrics in Analytics.

## Assessments mapping
01 UI pages; 02 REST endpoints; 03 PostgreSQL schema; 04 role checks; 05 route heuristic; 06 FastAPI tracking; 07 status/event engine; 08 mock integration adapters; 09 Compose; 10 branch/PR template; 11 GitHub Actions; 12 tests; 13 Swagger/Postman; 14 deployment notes; 15 incident playbook.

## Status changes and proof
On the Shipments page, the status selector updates lifecycle status. The Proof button records a recipient confirmation and marks the shipment delivered, releasing the assigned driver/vehicle.

## Deployment
For an assessment deployment, build and run the Compose stack on a VM, place a reverse proxy in front, configure HTTPS and a domain, replace demo credentials/secrets, configure backups/monitoring and restrict network access. See `docs/incident-playbook.md` and `docs/architecture.md`.
