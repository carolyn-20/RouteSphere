# RouteSphere Submission Notes

## Delivered
Integrated frontend, Express API, FastAPI tracking/route service, PostgreSQL schema, Docker Compose, demo seed data, unit tests, OpenAPI, Postman collection, and operating documentation.

## Demonstration
Start with `docker compose up --build`; browse to localhost:3000. Use demo role login. Create a shipment, dispatch it, simulate GPS events, update its status, record delivery proof and review Analytics.

## Mocked/limitations
Map display uses a stylized map panel and simulated positions. Route distances use haversine-based calculations and nearest-neighbour sequencing; not traffic-aware. Notifications and carrier/map integrations are mock adapters. Authentication is demo role selection/token logic; replace before production.
