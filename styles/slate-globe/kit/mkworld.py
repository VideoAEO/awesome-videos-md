"""Downloads the map shapes once and packs them into data/world.js. python3 mkworld.py"""
import json,os,urllib.request as u
A='https://cdn.jsdelivr.net/npm/world-atlas@2/'; B='https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
get=lambda x:u.urlopen(u.Request(x,headers={'User-Agent':'kit'}),timeout=120).read().decode()
def rd(o,p):
    if isinstance(o,float): return round(o,p)
    return [rd(x,p) for x in o] if isinstance(o,list) else o
def geo(name,p,keep=lambda q:True):
    f=[x for x in json.loads(get(B+name+'.geojson'))['features'] if x['geometry'] and keep(x['properties'])]
    return json.dumps({'type':'GeometryCollection','geometries':[{'type':x['geometry']['type'],'coordinates':rd(x['geometry']['coordinates'],p)} for x in f]},separators=(',',':'))
os.makedirs('data',exist_ok=True)
P={'C10':get(A+'countries-10m.json'),'C50':get(A+'countries-50m.json'),'L50':get(A+'land-50m.json'),
 'K10':geo('ne_10m_lakes',3,lambda q:(q.get('scalerank') or 0)<=5),'K50':geo('ne_50m_lakes',2),'RV':geo('ne_50m_rivers_lake_centerlines',2)}
open('data/world.js','w').write(''.join(f'const {k}={v};\n' for k,v in P.items())); print('ok')
