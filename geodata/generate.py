import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from geo import *
from shapely.ops import polygonize
clip=box(-1800,-15200,3270,7600)
def flat(g,tol=0.65):
 return [round(a) for p in g.simplify(tol).coords for a in p]
def street(n):
 if n in roads:return n
 return next(k for k in roads if k.startswith(n))
def cut(n,a=None,b=None):
 g=max(merged(street(n)),key=lambda l:l.length)
 return substring(g,g.project(Point(a)) if a else 0,g.project(Point(b)) if b else g.length)
def lot(i):
 return pt(lots[i][0].centroid)
def near(n,p):
 g=cut(n);return pt(g.interpolate(g.project(Point(p))))
features=[]
def f(z,n,d,g,w=None,h='',tag=''):
 def geom(x):
  if isinstance(x,tuple):return list(x)
  if type(x)==list:return [round(a) for p in x for a in p]
  return flat(x)
 features.append(dict(z=z,n=n,d=d,g=geom(g),w=geom(w) if w else [],h=h,tag=tag))
def line(z,n,d,a=None,b=None):
 f(z,street(n),d,cut(n,a,b))
f(0,'Vytauto g.','Kęstučio g. to the south entrance of Birutė Park',cut('Vytauto',(250,732),(120,1773)),cut('Vytauto',(250,732),(155,1039)),'Kęstučio g. to S. Dariaus ir S. Girėno g.')
f(0,'S. Daukanto g.','S. Dariaus ir S. Girėno g. to A. Mickevičiaus g.',cut('S. Daukanto',None,(111,369)),cut('S. Daukanto',(7,642),(111,369)),'Kęstučio g. to A. Mickevičiaus g.')
for n,d,g in [('A. Mickevičiaus g.','South side only · S. Daukanto g. to Birutės al.',cut('A. Mickevičiaus')),('Gedimino g.','Birutės al. to Meilės al.',cut('Gedimino')),('Birutės al. 36','Car park beside no. 36',(-165,246))]:
 f(0,n,d,g,g)
line(0,'S. Nėries','East from B. Oškinio g.',(215,90))
f(0,'Vytauto g. 53','Car park between no. 53 and J. Biliūno g. 3',(348,164))
line(0,'Neringos','Signed bays along the street')
f(0,'Neringos g. car park','Between Žvejų g. and Šermukšnių g.',lot(26))
line(0,'Kastyčio','Neringos g. to Naglio al.',(141,-539),(-49,-609))
f(0,'Kretingos g. 1–7','Car park extending to J. Janonio g.',lot(19),tag='check')
f(0,'Topolių g. 4','Car park · Šventoji',lot(123))
f(0,'Antano Valiuškos al.','Car park · Šventoji',lot(118))
line(0,'Gubojų','Signed bays · Šventoji')
road=next(g for g,t,n in ways if g.distance(Point(448,5492))==0 and t.get('highway')=='residential')
f(1,'Klaipėdos pl. 7C','Seaward access road · Nemirseta',substring(road,road.project(Point(448,5492)),road.length))
f(1,'Nemirseta car park','Beach access via Klaipėdos pl. 7C',lot(127))
line(1,'Žemynos','Plytų g. to Vytauto g.')
line(1,'Plytų','East side only · S. Dariaus ir S. Girėno g. to Žemynos g.',(396,1143),(388,1384))
f(1,'S. Dariaus ir S. Girėno g. 12A','Car park beside no. 12A',lot(17))
f(1,'S. Dariaus ir S. Girėno g.','Car park between Plytų g. and Sporto g.',lot(16))
line(1,'L. Vaineikio','Plytų g. to Vytauto g.',(495,866),(250,732))
line(1,'Medžiotojų','Ronžės g. to L. Vaineikio g.',(407,588),(358,778))
line(1,'Ronžės','Plytų g. to the entrance of the separate no. 5A lot',(548,624),(427,593))
line(1,'Vasario 16','Vytauto g. to the second driveway on the north side',None,(454,475))
line(1,'Vasario 16','Plytų g. to Zanavykų g.',(599,524),(904,729))
line(1,'J. Piktuižio','Signed bays along the street')
line(1,'Plytų','East side only · Vasario 16-osios g. to Kretingos g.',(599,524),(691,344))
f(1,'Jūratės g. × Vytauto g.','Car park at the junction',(514,-4),(514,-4),'Car park at the junction','dual')
line(1,'Gintaro','Maironio g. to Smilčių g.',(381,-248),(181,-326))
line(1,'Maironio','West side · Žvejų g. to Gintaro g.',(509,-636),(381,-248))
line(1,'Vytauto','West side only · Jūratės g. to Druskininkų g.',(489,-24),(820,-956))
line(1,'Sermiesčio','Signed bays along the street')
f(1,'Mokyklos g. 60','Car park · Šventoji',lot(103))
f(1,'Vilties tak.','Roadway · Šventoji',min(merged('Vilties tak.'),key=lambda l:l.length))
f(1,'Vilties tak. car park','Car park · Šventoji',lot(104))
line(2,'Vanagupės','Ajerų g. to Vytauto g.',(803,-1539),(999,-1446))
line(2,'Vanagupės','South boundary of no. 22 to Ajerų g.',(768,-1760),(803,-1539))
line(2,'Vanagupės','By Vytauto g. 155 and 157',(1136,-1836),(1000,-1974))
line(2,'Kontininkų','Užkanavės g. towards no. 9A',(624,-3118),(423,-3190))
line(2,'Užkanavės','Vaidilos g. north to the cycle path',(1137,-6254),(726,-6578))
f(0,'Vytauto g. 33','Signed pharmacy bays only',near('Vytauto',ad['Vytauto g. 33']),near('Vytauto',ad['Vytauto g. 33']),tag='free')
f(1,'Plytų g. 9','Signed pharmacy bays only',near('Plytų',ad['Plytų g. 9']),tag='free')
j=cut('J. Janonio',(582,156),(562,223))
f(3,'J. Janonio g.','Senojo Turgaus g. to Kretingos g.',j,j,tag='limit')
ground=collections.defaultdict(list)
def area(t):
 if t.get('natural') in ('beach','sand'):return 'sand'
 if t.get('natural')=='water' or t.get('waterway')=='riverbank':return 'water'
 if t.get('leisure')=='park':return 'park'
 if t.get('natural')=='wood' or t.get('landuse')=='forest':return 'wood'
 if t.get('landuse') in ('grass','cemetery','meadow'):return 'grass'
def poly(g,k):
 if not g.is_valid:g=g.buffer(0)
 if g.is_empty:return
 g=g.intersection(clip)
 for p in getattr(g,'geoms',[g]):
  if p.geom_type=='Polygon' and p.area>30:
   ground[k].append([flat(p.exterior,2)]+[flat(i,2) for i in p.interiors])
for e in json.load(open("park.json"))["elements"]:
 k=area(e['tags'])
 if k and e['type']=='relation':
  rings=[]
  for role in ['outer','inner']:
   lines=[LineString([proj(a) for a in m['geometry']]) for m in e['members'] if m.get('geometry') and m['role']==role]
   rings.append(unary_union(list(polygonize(lines))))
  poly(rings[0].difference(rings[1]),k)
co=linemerge(coast)
ground['sea'].append([flat(co,1.7)+[-40000,40000,-40000,-40000]])
layers=collections.defaultdict(list)
for g,t,n in ways:
 if not clip.intersects(g):continue
 k=area(t)
 if k and g.is_closed and len(g.coords)>3:poly(Polygon(g),k)
 if 'building' in t and g.is_closed and g.envelope.area>18:layers['building'].append(flat(g,0.8))
 if t.get('amenity')=='parking':layers['lots'].append(flat(g))
 if t.get('waterway') in ('river','stream','canal'):layers['river'].append(flat(g,1.2))
 if 'highway' in t:
  h=t['highway']
  k='main' if h in ['primary','secondary','trunk','tertiary'] else 'path' if h in ['cycleway','footway','steps','path','bridleway'] else 'small' if h in ['service','track'] else 'road'
  if t.get('man_made')=='pier' or 'pėsčiųjų tiltas' in n:k='road'
  layers[k].append(flat(g,0.9))
names=[]
for n in roads:
 for g in merged(n):
  if g.length>65 and g.intersects(clip):names.append([n,flat(g,1.1),int(g.length)])
names.sort(key=lambda p:-p[2])
data=dict(layers=layers,ground=ground,streets=names,ad=ad,features=features)
print(len(features),{k:len(v) for k,v in ground.items()})
F=features
def seg(n,a,b):
 g=max(merged(n+' g.'),key=lambda g:g.length)
 return [round(x) for p in substring(g,g.project(Point(a)),g.project(Point(b))).coords for x in p]
def lot(i):return list(pt(lots[i][0].centroid))
def add(n,d,g,z,tag='',price='',note=''):
 F.append(dict(n=n,d=d,g=g,z=z,tag=tag,w=[],h='',price=price,note=note))
F[30].update(d='West side · Gintaro g. to Druskininkų g.',g=seg('Vytauto',(545,-189),(820,-956)))
add('Vytauto g.','West side · Jūratės g. to Gintaro g.',seg('Vytauto',(489,-24),(545,-189)),1,'special')
add('Vytauto g. 87','Car park by no. 87 near Kastyčio g.',[578,-363],1,'special')
add('Vytauto g.','S. Dariaus ir S. Girėno g. to the south entrance of Birutė Park',seg('Vytauto',(155,1039),(120,1773)),4,'winter')
add('S. Daukanto g.','Kęstučio g. to S. Dariaus ir S. Girėno g.',seg('S. Daukanto',(7,642),(-102,930)),4,'winter')
add('Sports Arena · Sporto g.','Car park beside the sports centre',lot(15),4,'reported', 'Reported free parking','Check event restrictions. The nearby bays on S. Dariaus ir S. Girėno g. have separate rules.')
add('Sports Arena · south lot','Across the roundabout near S. Dariaus ir S. Girėno g. 49',lot(12),4,'reported','Reported free parking','Use the signed arena lot. Check for event restrictions and reserved spaces.')
for i,n,d in [(29,'Malūno g.','Street bays near no. 2C'),(30,'Malūno g.','Street bays near no. 6C'),(58,'Sodų g.','Street bays near no. 4'),(67,'Sodų g.','Street bays near no. 12'),(68,'Sodų g.','Street bays near no. 8'),(64,'Sodų g.','Street bays near no. 27')]:
 add(n,d,lot(i),4,'bay','','Mapped street bays in an area reported to have free parking. Check signs for access and time limits.')
add('Ganyklų g.','Near Žvejų g. · look for signed public bays',lot(28),4,'checkbay','Check access on arrival','Free parking is reported on parts of Ganyklų g. The lot is mapped, but public access and its own charges are unconfirmed.')
add('Ronžės g. 5A','Year-round lot · separate tariff',lot(18),5,'lot','€1 / hour · €15 for 24 hours','Open around the clock. The daily rate applies after 24 continuous hours. Check the posted tariff.')
add('Lidl · Klaipėdos pl. 59','UP306 · store car park',lot(73),5,'lot','€2 / hour · first hour free while open','Start your UNIPARK session immediately. Outside store hours the hourly charge starts on arrival.')
add('Maxima · Klaipėdos pl. 42','K42 · by the bus station',lot(52),5,'lot','2 hours free per day · then €3 / 30 min','Time accumulates across visits. Check your plate at the payment terminal before leaving. App fees may apply.')
open("../src/data.json","w").write(json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
