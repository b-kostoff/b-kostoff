import pyarrow.parquet as pq, shapely.wkb as W, json, math
from shapely.geometry import Polygon, MultiPolygon, LineString
LAT0,LON0=42.2917,-85.5872
KX=math.cos(math.radians(LAT0))*111320.0; KY=110574.0
Q=2  # half-meter units
def pr(c): return (round((c[0]-LON0)*KX*Q), round((c[1]-LAT0)*KY*Q))
def enc(coords, closed=False):
  pts=[pr(c) for c in coords]
  if closed and len(pts)>1 and pts[0]==pts[-1]: pts=pts[:-1]
  out=[];px=py=0;last=None
  for p in pts:
    if p==last: continue
    out+= [p[0]-px,p[1]-py]; px,py=p; last=p
  return out
OUT='/home/user/b-kostoff/kalamazoo-cab/data/'
# roads
DRIVE=['motorway','trunk','primary','secondary','tertiary','unclassified','residential','living_street','unknown','service']
from collections import Counter
rows=[x for x in pq.read_table('data/roads.parquet').to_pylist() if x['subtype']=='road' and x['class'] in DRIVE]
lines=[[pr(c) for c in W.loads(x['geometry']).coords] for x in rows]
cnt=Counter()
for L in lines:
  for p in set(L): cnt[p]+=1
  cnt[L[0]]+=1; cnt[L[-1]]+=1
def dp(P,tol):
  if len(P)<3: return P
  a,b=P[0],P[-1]; dx,dy=b[0]-a[0],b[1]-a[1]; d2=dx*dx+dy*dy or 1
  best,bi=-1,0
  for i in range(1,len(P)-1):
    px,py=P[i][0]-a[0],P[i][1]-a[1]
    t=max(0,min(1,(px*dx+py*dy)/d2)); ex,ey=px-t*dx,py-t*dy; e=ex*ex+ey*ey
    if e>best: best,bi=e,i
  if best<=tol*tol: return [a,b]
  return dp(P[:bi+1],tol)[:-1]+dp(P[bi:],tol)
names=[''];nidx={'':0}; R=[]
for x,L in zip(rows,lines):
  out=[L[0]]; start=0
  for i in range(1,len(L)):
    if i==len(L)-1 or cnt[L[i]]>1:
      out+=dp(L[start:i+1],1.6)[1:]; start=i
  n=((x['names'] or {}).get('primary') or '')
  if n not in nidx: nidx[n]=len(names); names.append(n)
  e=[];px=py=0;last=None
  for p in out:
    if p==last: continue
    e+=[p[0]-px,p[1]-py]; px,py=p; last=p
  if len(e)>=4: R.append([DRIVE.index(x['class']),nidx[n]]+e)
json.dump({'cls':DRIVE,'names':names,'r':R},open(OUT+'roads.json','w'),separators=(',',':'))
# buildings
B=[]
for x in pq.read_table('data/buildings.parquet').to_pylist():
  g=W.loads(x['geometry'])
  if isinstance(g,MultiPolygon): g=max(g.geoms,key=lambda p:p.area)
  a=g.area*KX*KY
  if a<25: continue
  g=g.simplify(0.000007)
  h=x['height'] or ((x['num_floors'] or 0)*3.4) or (5 if a<160 else 7 if a<700 else 9 if a<3000 else 11)
  e=enc(g.exterior.coords,True)
  if len(e)>=6: B.append([round(min(h,90)*2)]+e)
json.dump(B,open(OUT+'buildings.json','w'),separators=(',',':'))
# areas
KIND={'golf':2,'park':1,'recreation':1,'protected':1,'cemetery':4,'agriculture':3,'horticulture':3,'education':5,'campground':1}
A=[];L=[]
for x in pq.read_table('data/landuse.parquet').to_pylist():
  k=KIND.get(x['subtype'])
  if k is None: continue
  if x['subtype']=='golf' and x['class'] not in ('golf_course','fairway','green','rough','driving_range',None): pass
  g=W.loads(x['geometry'])
  for p in (g.geoms if isinstance(g,MultiPolygon) else [g]):
    if p.geom_type!='Polygon' or p.area*KX*KY<200: continue
    e=enc(p.simplify(0.00002).exterior.coords,True)
    if len(e)>=6: A.append([k]+e)
for x in pq.read_table('data/water.parquet').to_pylist():
  if x['class'] in ('swimming_pool','wastewater'): continue
  g=W.loads(x['geometry'])
  if g.geom_type=='LineString':
    w={'river':16,'canal':6,'stream':4}.get(x['subtype'],3)
    L.append([w]+enc(g.simplify(0.00001).coords))
  else:
    for p in (g.geoms if isinstance(g,MultiPolygon) else [g]):
      e=enc(p.simplify(0.00001).exterior.coords,True)
      if len(e)>=6: A.append([0]+e)
A.sort(key=lambda a:(a[0]!=3, a[0]!=5, a[0]!=2, a[0]))  # farm first, water last
A.sort(key=lambda a:a[0]==0)
json.dump({'a':A,'l':L},open(OUT+'areas.json','w'),separators=(',',':'))
print(len(R),len(B),len(A),len(L))
