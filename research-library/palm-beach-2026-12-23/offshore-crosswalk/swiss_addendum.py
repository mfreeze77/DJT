#!/usr/bin/env python3
"""Supplement audit.py with Swiss judgment's named entities and banking institutions."""
import csv,io,zipfile,re,json,collections,sys,pathlib
z=zipfile.ZipFile(sys.argv[1]); out=pathlib.Path(sys.argv[2]);out.mkdir(exist_ok=True)
def rows(f):
 with z.open(f) as h:yield from csv.DictReader(io.TextIOWrapper(h,encoding='utf-8-sig',newline=''))
patterns={k:re.compile(v,re.I) for k,v in {
'madura':r'\bmadura\s+holding',
'jamari':r'\bjamari\s+holding',
'destriero':r'\bdestriero\s+investment',
'aquagem':r'\baquagem\s+investment',
'white_garden':r'\bwhite\s+garden\b',
'dr_holding':r'\bdr\s+holding\b',
'ribovax':r'\bribovax\b',
'uralkali':r'\buralkali\b',
'aries_trust':r'\baries\s+trust\b',
'montrago':r'\bmontrago\b',
'talasea':r'\btalasea\b',
'marfin':r'\bmarfin\b',
'laiki':r'\blaiki\b',
'citibank_or_citi_private':r'\b(citibank|citi\s+private\s+bank)\b',
'standard_chartered':r'\bstandard\s+chartered\b',
'pictet':r'\bpictet\b',
'blancaflor':r'\bblancaflor\s+investment',
'gettransport':r'\bgettransport\b'
}.items()}
matches=collections.defaultdict(set);nmap={}
for f in z.namelist():
 if not f.startswith('nodes-'):continue
 for r in rows(f):
  s=' '.join(r.get(k,'') for k in ['name','former_name','original_name'])
  for k,p in patterns.items():
   if p.search(s):
    matches[k].add(r['node_id']);nmap[r['node_id']]=(f,r)
core={'10103334','12108244','13011230','12139349','11000214','10121832','12131378'}
groups={'xitrans':{'10103334','12108244','13011230','12139349','11000214'},'talasea_montrago':{'10121832','12131378'},'liquid_funding':{'82004676','80063035','80094344'}}
adj=collections.defaultdict(set); seeds=set().union(*matches.values(),*groups.values());selected=[]
for rowno,r in enumerate(rows('relationships.csv'),2):
 a,b=r['node_id_start'],r['node_id_end']
 if a in seeds:adj[a].add(b)
 if b in seeds:adj[b].add(a)
 if a=='10121832' or b=='10121832' or (a=='240221439' and b=='240210945'):selected.append((rowno,r))
wanted={i for _,r in selected for i in [r['node_id_start'],r['node_id_end']]}
for f in z.namelist():
 if not f.startswith('nodes-'):continue
 for r in rows(f):
  if r['node_id'] in wanted:nmap[r['node_id']]=(f,r)
def safe_name(i):
 f,r=nmap.get(i,('',{}));return '[address omitted]' if f=='nodes-addresses.csv' else r.get('name','')
def hood(s):return set().union(*(adj[i] for i in s)) if s else set()
audit={'name_patterns':{k:p.pattern for k,p in patterns.items()},'counts':{k:len(matches[k]) for k in patterns},'comparisons':{},'limits':'Name candidates not verified identity; public graph edges are not cash transfers. Swiss judgment and ICIJ use distinct scopes; address and intermediary overlap not payment.'}
for label,ids in groups.items():
 for k in patterns:
  vals=matches[k]
  audit['comparisons'][label+'__'+k]={'direct_crossing_pairs':sorted([i,j] for i in ids for j in adj[i]&vals if i!=j),'shared_neighbors_excluding_seed_groups':sorted((hood(ids)&hood(vals))-(ids|vals))}
with (out/'icij-talasea-roles.csv').open('w',newline='') as h:
 w=csv.writer(h);w.writerow(['csv_row','start_id','start_name','end_id','end_name','rel_type','link','start_date','end_date','source_dataset'])
 for rowno,r in selected:
  a,b=r['node_id_start'],r['node_id_end'];w.writerow([rowno,a,safe_name(a),b,safe_name(b),r['rel_type'],r['link'],r['start_date'],r['end_date'],r['sourceID']])
json.dump(audit,(out/'icij-swiss-name-audit.json').open('w'),indent=2)
print(audit['counts'])
for k,v in audit['comparisons'].items():
 if v['direct_crossing_pairs'] or v['shared_neighbors_excluding_seed_groups']:print(k,v)
