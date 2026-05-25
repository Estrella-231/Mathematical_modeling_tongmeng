import csv, heapq, collections
edges=list(csv.DictReader(open("workspace/data/data_clean/road_edges.csv",encoding="utf-8")))
ods=list(csv.DictReader(open("workspace/data/data_clean/od_demand_scenarios.csv",encoding="utf-8")))
g=collections.defaultdict(list)
for e in edges:
    w=float(e["length_m"])
    g[e["from_node"]].append((e["to_node"],w))
    if e["direction"]=="bidirectional":
        g[e["to_node"]].append((e["from_node"],w))
def dist(s,t):
    q=[(0,s)]; seen={}
    while q:
        d,u=heapq.heappop(q)
        if u in seen: continue
        seen[u]=d
        if u==t: return d
        for v,w in g[u]:
            if v not in seen: heapq.heappush(q,(d+w,v))
    return None
vals=[dist(r["origin"],r["destination"]) for r in ods]
ok=[v for v in vals if v is not None]
print(f"reachable={len(ok)}/{len(vals)},avg_path_m={sum(ok)/len(ok):.1f},max_path_m={max(ok):.1f}")
