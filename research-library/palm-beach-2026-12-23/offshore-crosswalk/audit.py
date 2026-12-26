#!/usr/bin/env python3
"""Public ICIJ graph audit, name matching is not identity or transaction evidence.
Usage: python audit.py <ICIJ zip> <repo offshore_node_review.csv> <output dir>
"""
import csv,io,zipfile,re,json,collections,hashlib,pathlib,sys
zpath,vebpath,outpath=map(pathlib.Path,sys.argv[1:]); outpath.mkdir(parents=True,exist_ok=True)
z=zipfile.ZipFile(zpath)
def rows(n):
 with z.open(n) as f: yield from csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig',newline=''))
def norm(s):return ' '.join(re.sub(r'[^\w]+',' ',s.casefold()).split())
patterns={
 'rybolovlev':r'rybolovlev|ribolovlev|rybolowlew|ribolowlew',
 'xitrans':r'\bxitrans\b',
 'merco_trustees':r'\bmerco trustees\b',
 'virgo_trust':r'\bvirgo trust\b',
 'ilex_fidutrust':r'\bilex fidutrust\b',
 'county_road_property':r'\bcounty road propert',
 'trump_properties':r'\btrump propert',
 'donald_trump_or_org':r'\b(donald (?:j )?trump|trump donald|trump organi[sz]ation)\b',
 'city_national_lender':r'\bcity national (bank|mortgage|bancshare)',
 'city_national_broad':r'\bcity national\b',
 'abess':r'\babess\b',
 'jeffrey_epstein':r'\b(jeffrey|jeffery|jeff)\b.{0,20}\bepstein\b|\bepstein\b.{0,20}\b(jeffrey|jeffery|jeff)\b',
 'gosman':r'\bgosman\b',
 'luzinski':r'\bluzinski\b',
 'maison':r'\bmaison de l amit',
 'deutsche_bank':r'\bdeutsche bank\b',
 'bayrock':r'\bbayrock\b',
 'sater':r'\b(felix sater|sater felix)\b',
 'treehouse_capital':r'\btreehouse capital\b',
 'ringham_investment':r'\bringham investment\b',
 'accent_delight':r'\baccent delight\b',
 'mei_invest':r'\bmei invest\b',
 'sazonov':r'\b(mikhail sazonov|sazonov mikhail)\b',
 'liquid_funding':r'\bliquid funding\b',
 'bouvier':r'\b(yves bouvier|bouvier yves)\b',
}
pats={k:re.compile(v) for k,v in patterns.items()}
matches=collections.defaultdict(set); nodes={}; counts={}
for n in z.namelist():
 if not n.startswith('nodes-'):continue
 count=0
 for r in rows(n):
  count+=1
  s=' '.join(norm(r.get(k,'')) for k in ['name','original_name','former_name'])
  hit=[k for k,p in pats.items() if p.search(s)]
  if hit:
   i=r['node_id'];nodes[i]=(n,r)
   for k in hit:matches[k].add(i)
 counts[n]=count
# Anchored by the exact ICIJ Xitrans record and its documented neighbors; separate provider-name variants and trust homonyms, not identity merges.
core={'10103334','12108244','13011230','12139349'}
provider={'11000214','13004752','13006593'}
epstein={'80063035','82004676'}
namesets={k:matches[k] for k in pats}
with vebpath.open(newline='') as f:veb={r['node_id'] for r in csv.DictReader(f)}
groups={'xitrans_core':core,'ilex_provider_candidates':provider,'epstein_liquid_funding':epstein,'existing_veb_review':veb,**{k:v for k,v in namesets.items() if k not in ('xitrans','rybolovlev','merco_trustees','ilex_fidutrust','liquid_funding')}}
adj=collections.defaultdict(set); allids=set().union(*groups.values()); edges=[]; relcount=0; core_edges=[]
for rowno,r in enumerate(rows('relationships.csv'),2):
 relcount+=1;a,b=r['node_id_start'],r['node_id_end']
 if a in allids:adj[a].add(b)
 if b in allids:adj[b].add(a)
 if a in allids or b in allids:edges.append((rowno,r))
 if a=='10103334' or b=='10103334' or a in epstein or b in epstein:core_edges.append((rowno,r))
def hood(s):return set().union(*(adj[i] for i in s)) if s else set()
result={}
for name,ids in groups.items():
 if name=='xitrans_core':continue
 b=hood(ids)
 for label,a in [('core',core),('core_and_provider',core|provider)]:
  if name=='ilex_provider_candidates' and label=='core_and_provider':continue
  result[label+'__'+name]={'candidate_nodes':len(ids),'direct_crossing_pairs':sorted([i,j] for i in a for j in adj[i]&ids if i!=j),'shared_neighbor_ids':sorted(hood(a)&b),'shared_neighbors_excluding_seed_groups':sorted((hood(a)&b)-(a|ids))}
wanted={x for _,r in core_edges for x in [r['node_id_start'],r['node_id_end']]}
for n in z.namelist():
 if not n.startswith('nodes-'):continue
 for r in rows(n):
  i=r['node_id']
  if i in wanted:nodes[i]=(n,r)
def safe_name(i):
 n,r=nodes.get(i,('',{}));return '[address omitted]' if n=='nodes-addresses.csv' else r.get('name','')
# Only known related roles for the specific Epstein record and the Xitrans company; not bulk unrelated personal names.
with (outpath/'icij-core-roles.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['csv_row','start_id','start_name','end_id','end_name','relationship','link','start_date','end_date','status','source_dataset'])
 for rowno,r in core_edges:
  a,b=r['node_id_start'],r['node_id_end']
  if '10103334' not in [a,b] and not (a=='80063035' and b=='82004676'):continue
  w.writerow([rowno,a,safe_name(a),b,safe_name(b),r['rel_type'],r['link'],r['start_date'],r['end_date'],r['status'],r['sourceID']])
audit={'publisher':'International Consortium of Investigative Journalists Offshore Leaks Database','archive_sha256':hashlib.file_digest(zpath.open('rb'),'sha256').hexdigest(),'generation_marker':[n for n in z.namelist() if n.startswith('GENERATED_')],'node_rows':counts,'relationship_rows':relcount,'name_patterns':patterns,'name_match_counts':{k:len(matches[k]) for k in pats},'core_node_ids':sorted(core),'provider_candidate_ids':sorted(provider),'epstein_liquid_funding_ids':sorted(epstein),'existing_veb_node_count':len(veb),'core_company_degree':len(adj['10103334']),'ilex_intermediary_degree':len(adj['11000214']),'epstein_node_degree':len(adj['80063035']),'liquid_funding_node_degree':len(adj['82004676']),'comparison':result,'limit':'Undirected neighborhood comparisons, not ownership or payment paths. Source graph includes generic addresses and agents; name homonyms unverified. No inferred identity or illegal activity. Name searches only over name/original_name/former_name.'}
json.dump(audit,(outpath/'icij-crosswalk-audit.json').open('w'),indent=2)
print('counts',audit['name_match_counts'],'rows',counts,relcount)
for k,v in result.items():
 if v['direct_crossing_pairs'] or v['shared_neighbors_excluding_seed_groups']:print(k,v)
