import csv
zones=list(csv.DictReader(open("workspace/data/data_clean/parking_zones.csv",encoding="utf-8")))
slot=2.4
confirmed=sum(float(z["effective_area_m2"])/slot for z in zones if z["fire_lane_clear"]=="confirmed")
draft=sum(float(z["effective_area_m2"])/slot for z in zones if z["fire_lane_clear"]!="no_parking")
blocked=sum(1 for z in zones if z["fire_lane_clear"]=="no_parking")
print(f"zones={len(zones)},confirmed_capacity={confirmed:.0f},draft_capacity={draft:.0f},no_parking_zones={blocked}")
