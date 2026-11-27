from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime, timezone
from math import radians, sin, cos, sqrt, atan2
from typing import Optional
app=FastAPI(title='RouteSphere Tracking & Route Service',version='1.0.0')
events=[]
class GPS(BaseModel):
 shipment_id:str
 vehicle_id:str
 latitude:float=Field(ge=-90,le=90)
 longitude:float=Field(ge=-180,le=180)
 recorded_at:datetime
 event_key:Optional[str]=None
class Stop(BaseModel):
 name:str
 latitude:float=Field(ge=-90,le=90)
 longitude:float=Field(ge=-180,le=180)
class RouteRequest(BaseModel):
 stops:list[Stop]
 start:Optional[Stop]=None
def haversine(a,b):
 R=6371;lat1,lon1,lat2,lon2=map(radians,[a.latitude,a.longitude,b.latitude,b.longitude]);dlat=lat2-lat1;dlon=lon2-lon1;x=sin(dlat/2)**2+cos(lat1)*cos(lat2)*sin(dlon/2)**2;return 2*R*atan2(sqrt(x),sqrt(1-x))
@app.get('/health')
def health():return {'status':'ok','service':'tracking'}
@app.post('/gps')
def ingest(g:GPS):
 if g.event_key and any(e.get('event_key')==g.event_key for e in events):return {'accepted':False,'duplicate':True}
 e=g.model_dump();e['received_at']=datetime.now(timezone.utc);events.append(e);return {'accepted':True,'duplicate':False,'event_id':len(events)}
@app.get('/gps/{shipment_id}')
def history(shipment_id:str):
 data=[e for e in events if e['shipment_id']==shipment_id];return sorted(data,key=lambda e:e['recorded_at'])
@app.get('/latest/{shipment_id}')
def latest(shipment_id:str):
 data=[e for e in events if e['shipment_id']==shipment_id];
 if not data:raise HTTPException(404,'No GPS data yet')
 e=max(data,key=lambda x:x['recorded_at']);return e
@app.get('/eta/{shipment_id}')
def eta(shipment_id:str):
 data=[e for e in events if e['shipment_id']==shipment_id];
 if not data:raise HTTPException(404,'No GPS data yet')
 latest_event=max(data,key=lambda x:x['recorded_at']);return {'shipment_id':shipment_id,'latest':latest_event,'estimated_minutes':25,'estimate_type':'demo estimate'}
@app.post('/routes/optimize')
def optimize(r:RouteRequest):
 if not r.stops:return {'ordered_stops':[],'distance_km':0,'estimated_minutes':0,'method':'nearest-neighbour'}
 remaining=r.stops[:];cur=r.start or remaining.pop(0);ordered=[cur];distance=0
 while remaining:
  nxt=min(remaining,key=lambda p:haversine(cur,p));distance+=haversine(cur,nxt);ordered.append(nxt);remaining.remove(nxt);cur=nxt
 return {'ordered_stops':[s.model_dump() for s in ordered],'distance_km':round(distance,2),'estimated_minutes':round(distance/30*60),'method':'nearest-neighbour heuristic; traffic and time windows are not considered'}
