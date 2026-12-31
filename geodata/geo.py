import sys,json,collections,re,math

from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union,linemerge,substring
def proj(p):
 return (round((p['lon']-21.06)*62450),round((55.92-p['lat'])*111340))
els=json.load(open("osm2.json"))['elements']
seen={(e["type"],e["id"]) for e in els};els.extend(e for e in json.load(open("south.json"))["elements"] if (e["type"],e["id"]) not in seen)
roads=collections.defaultdict(list);lots=[];ad={}; ways=[];coast=[]
for e in els:
 t=e.get("tags",{})
 n=t.get("name","").replace(" gatvė"," g.").replace(" alėja"," al.").replace(" plentas"," pl.").replace(" takas"," tak.")
 if e['type']=='relation':continue
 g=LineString([proj(a) for a in e['geometry']]) if 'geometry' in e else Point(proj(e))
 if 'addr:street' in t and 'addr:housenumber' in t:
  ad[t['addr:street'].replace(" gatvė"," g.").replace(" alėja"," al.").replace(" plentas"," pl.")+" "+t['addr:housenumber']]=tuple(map(round,g.centroid.coords[0]))
 if e['type']!='way' or not g.length:continue
 if t.get('natural')=='coastline':coast.append(g)
 if 'highway' in t and n:roads[n].append(g)
 if t.get('amenity')=='parking':lots.append((g,t))
 ways.append((g,t,n))
def merged(s):
 a=unary_union(roads[s])
 return [a] if a.geom_type=='LineString' else list(linemerge(a).geoms) if linemerge(a).geom_type!='LineString' else [linemerge(a)]
def pt(g):return tuple(map(round,g.coords[0]))
def ls(reg):
 for k in sorted(roads):
  if re.search(reg,k):
   print(k,*[(pt(g),pt(g.reverse()),int(g.length)) for g in merged(k) if g.length>12])
def addr(reg):
 for k,p in sorted(ad.items()):
  if re.search(reg,k):print(k,p)
