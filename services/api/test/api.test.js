import test from 'node:test';import assert from 'node:assert/strict';import {store} from '../src/store.js';
test('demo store seeds shipments, drivers and vehicles',()=>{assert.ok(store.shipments.length>=1);assert.ok(store.drivers.length>=1);assert.ok(store.vehicles.length>=1)});
test('shipment statuses use expected lifecycle labels',()=>{const allowed=['created','assigned','picked_up','in_transit','delivered','exception','cancelled'];assert.ok(store.shipments.every(s=>allowed.includes(s.status)))});
test('vehicles have positive capacities',()=>{assert.ok(store.vehicles.every(v=>v.capacityKg>0))});
