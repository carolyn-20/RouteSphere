from fastapi.testclient import TestClient
from app.main import app,events
client=TestClient(app)
def setup_function():events.clear()
def test_health():assert client.get('/health').json()['status']=='ok'
def test_gps_accept_and_duplicate():
 payload={'shipment_id':'s1','vehicle_id':'v1','latitude':12.9,'longitude':77.6,'recorded_at':'2026-01-01T10:00:00Z','event_key':'unique'}
 assert client.post('/gps',json=payload).json()['accepted']
 assert client.post('/gps',json=payload).json()['duplicate']
def test_invalid_coordinates_rejected():
 payload={'shipment_id':'s1','vehicle_id':'v1','latitude':200,'longitude':77.6,'recorded_at':'2026-01-01T10:00:00Z'}
 assert client.post('/gps',json=payload).status_code==422
def test_route_optimizes_sequence():
 payload={'stops':[{'name':'A','latitude':12.9,'longitude':77.6},{'name':'B','latitude':12.91,'longitude':77.61}]}
 result=client.post('/routes/optimize',json=payload).json();assert len(result['ordered_stops'])==2
