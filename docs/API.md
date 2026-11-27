# API overview

Base URL `http://localhost:4000/api` (Bearer token optional for demo).

- `POST /auth/login` — create demo token, roles: admin, dispatcher, driver, warehouse, customer
- `GET /dashboard` — KPIs
- `GET/POST /shipments` — list/create; `GET /shipments/:id`; `PATCH /shipments/:id/status`
- `POST /shipments/:id/dispatch` — assign driver and vehicle; checks availability/capacity
- `POST /shipments/:id/proof` — delivery confirmation
- `GET/POST/PATCH /drivers`
- `GET/POST/PATCH /vehicles`
- `GET/POST/PATCH /inventory`
- `GET/POST/PATCH /maintenance`
- `GET /analytics`, `/proofs`, `/events`
- Tracking API: `POST /gps`, `GET /gps/:shipment_id`, `GET /latest/:shipment_id`, `GET /eta/:shipment_id`, `POST /routes/optimize`
