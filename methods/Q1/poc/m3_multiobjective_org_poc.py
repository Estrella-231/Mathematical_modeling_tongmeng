import csv
edges=list(csv.DictReader(open("workspace/data/data_clean/road_edges.csv",encoding="utf-8")))
base=0; improved=0; changed=0
for e in edges:
    length=float(e["length_m"]); width=max(float(e["width_m"]),1)
    conflict=(1.5 if e["bottleneck_flag"]=="1" else 1.0)*length/width
    travel=length/20
    base += 0.55*travel + 0.45*conflict
    if e["bottleneck_flag"]=="1":
        conflict*=0.70; travel*=1.05; changed+=1
    improved += 0.55*travel + 0.45*conflict
gain=(base-improved)/base*100
print(f"changed_edges={changed},objective_gain_pct={gain:.2f},base={base:.1f},scenario={improved:.1f}")
