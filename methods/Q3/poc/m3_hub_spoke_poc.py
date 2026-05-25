import csv, heapq, collections
edges=list(csv.DictReader(open("workspace/data/data_clean/road_edges.csv",encoding="utf-8")))
stops=list(csv.DictReader(open("workspace/data/data_clean/candidate_stops.csv",encoding="utf-8")))
g=collections.defaultdict(list)
for e in edges:
    w=float(e["length_m"]); a=e["from_node"]; b=e["to_node"]
    g[a].append((b,w)); g[b].append((a,w))
q=[(0,"N040")]; dist={}
while q:
    d,u=heapq.heappop(q)
    if u in dist: continue
    dist[u]=d
    for v,w in g[u]:
        if v not in dist: heapq.heappush(q,(d+w,v))
vals=[dist.get(s["node_id"]) for s in stops if dist.get(s["node_id"]) is not None]
print(f"reachable_stops={len(vals)}/{len(stops)},avg_hub_dist_m={sum(vals)/len(vals):.1f},max_hub_dist_m={max(vals):.1f}")
