# Incident simulation playbook

## 1. Incorrect GPS location
Check incoming event payload, latitude/longitude bounds, recorded timestamp, vehicle/shipment association and event deduplication. Preserve event history. Determine latest position by event timestamp, not arrival order. Add regression test for stale event.

## 2. Tracking delayed
Check service health, request logs, API latency, event arrival rate and worker backlog. Confirm retry behavior and monitor recovery.

## 3. Route calculation failure
Validate stop coordinates, request payload, timeout and provider/mock status. Fall back to documented heuristic where appropriate and expose a safe error.

## 4. Queue backlog
Inspect queue depth, consumer health, processing failures and retry storm. Pause unsafe retries, recover dead-letter jobs, scale consumers if safe.

## 5. Notification outage
Check provider response/limits, retry schedule, idempotency and queued messages. Avoid duplicate customer messages.

RCA template: impact; timeline; detection; root cause; resolution; regression test; preventive action; owner.
