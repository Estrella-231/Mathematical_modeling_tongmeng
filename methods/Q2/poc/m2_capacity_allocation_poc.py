import csv
zones=list(csv.DictReader(open("workspace/data/data_clean/parking_zones.csv",encoding="utf-8")))
bd={r["building_id"]:r for r in csv.DictReader(open("workspace/data/data_clean/building_demand.csv",encoding="utf-8"))}
slot=2.4; demand=0; served=0; usable=0
for z in zones:
    if z["fire_lane_clear"]=="no_parking": continue
    cap=float(z["effective_area_m2"])/slot; usable+=1
    b=bd.get(z["nearest_building"])
    d=0 if not b else float(b["population_proxy"])*float(b["peak_period_weight"])*0.35
    demand+=d; served+=min(cap,d)
ratio=served/demand if demand else 0
print(f"usable_zones={usable},served_demand={served:.1f},local_demand={demand:.1f},coverage={ratio:.3f}")
