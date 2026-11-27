# Architecture

Browser → Next.js app → Express REST API → business services/data. Tracking and route calculations are delegated to FastAPI. PostgreSQL is the intended durable store and Redis is provisioned for caching/queues. This starter currently keeps demo CRUD state in process memory; DB schema is provided and persistence wiring is a known gap. The FastAPI event store is also in-memory.

Data flow: Dispatcher creates shipment → API validates → dispatcher assigns available driver and vehicle → GPS simulation posts events to tracking service → latest timestamped event determines location → delivery proof completes shipment and releases assigned driver/vehicle.
