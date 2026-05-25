import csv
edges=list(csv.DictReader(open("workspace/data/data_clean/road_edges.csv",encoding="utf-8")))
scores=[]
for e in edges:
    width=max(float(e["width_m"]),1)
    modes=len(e["passable_modes"].split(";"))
    bottleneck=1.5 if e["bottleneck_flag"]=="1" else 1.0
    score=float(e["length_m"])*modes*bottleneck/width
    scores.append((score,e["edge_id"]))
total=sum(s for s,_ in scores)
top=max(scores)
print(f"edges={len(edges)},total_conflict={total:.1f},top_edge={top[1]},top_score={top[0]:.1f}")
