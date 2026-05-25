import csv
stops=list(csv.DictReader(open("workspace/data/data_clean/candidate_stops.csv",encoding="utf-8")))
bd={r["building_id"]:float(r["population_proxy"]) for r in csv.DictReader(open("workspace/data/data_clean/building_demand.csv",encoding="utf-8"))}
uncovered=set(bd); chosen=[]; covered=set()
for _ in range(5):
    best=None
    for s in stops:
        cov=set(x for x in s["covered_buildings"].split(";") if x in uncovered)
        score=sum(bd[x] for x in cov)
        if best is None or score>best[0]: best=(score,s,cov)
    if not best or best[0]<=0: break
    chosen.append(best[1]["stop_id"]); covered |= best[2]; uncovered -= best[2]
total=sum(bd.values()); cov=sum(bd[x] for x in covered)/total
print(f"selected={len(chosen)},demand_coverage={cov:.3f},chosen={'/'.join(chosen)}")
