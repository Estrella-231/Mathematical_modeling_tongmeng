import csv
zones=list(csv.DictReader(open("workspace/data/data_clean/parking_zones.csv",encoding="utf-8")))
bd={r["building_id"]:r for r in csv.DictReader(open("workspace/data/data_clean/building_demand.csv",encoding="utf-8"))}
slot=2.4; pressures=[]
for z in zones:
    if z["fire_lane_clear"]=="no_parking": continue
    cap=max(float(z["effective_area_m2"])/slot,1)
    b=bd.get(z["nearest_building"])
    d=0 if not b else float(b["population_proxy"])*float(b["peak_period_weight"])*0.35
    pressures.append((d/cap,z["zone_id"]))
over=sum(1 for p,_ in pressures if p>1)
top=max(pressures)
print(f"zones={len(pressures)},overloaded={over},max_pressure={top[0]:.2f},top_zone={top[1]}")
