# 数据模板填写状态 / Data Template Fill Status

> 更新时间 / Updated: 2026-05-25 00:22:10 +08:00  
> 目的 / Purpose: 说明 `workspace/data/data_templates/` 里哪些表已经可审计，哪些还必须人工补充。

## 总结 / Summary

中文：现在不是所有模板都要你从头填。已有三张表已有内容，但属于“地图标注/模型假设”，还需要复核；另外三张核心空间表仍为空，必须人工补；接驳车参数已按题面和合理假设填了预设值。

English: Not every template needs to be filled from scratch. Three tables already contain map annotations or assumptions and need review; three core spatial tables are still empty and must be manually completed; shuttle parameters have been preliminarily filled from the problem statement and assumptions.

## 表格状态 / Table Status

| 模板 / Template | 当前行数 / Rows | 当前状态 / Status | 现在要做什么 / What to do now |
|---|---:|---|---|
| `network_nodes_template.csv` | 48 | 已有地图节点标注 / Has map node annotations | 复核节点名称、类型、像素坐标、是否遗漏关键点。 |
| `building_demand_template.csv` | 48 | 已有需求代理估计 / Has demand proxy estimates | 复核人口代理是否合理；这些不是实测人数。 |
| `od_demand_scenarios_template.csv` | 144 | 已有 OD 情景估计 / Has OD scenario estimates | 复核起终点、低/中/高需求；这些是情景假设。 |
| `road_edges_template.csv` | 61 | 已有道路连接草案 / Draft road edges filled | 需要复核长度、宽度、方向、瓶颈标记；长度来自粗略比例假设。 |
| `parking_zones_template.csv` | 13 | 部分已用户确认 / Partially user-confirmed | 西门/南门禁停已确认；东南门允许停车已确认；宿舍楼一楼停车已确认（PZ001/002/007面积已更新）；25号楼为教学楼（已修正）；剩余区域消防通道状态仍需复核。 |
| `candidate_stops_template.csv` | 14 | 已有候选草案 / Draft candidates filled | 需要人工确认：可停靠性、干扰等级、覆盖建筑。 |
| `shuttle_params_template.csv` | 8 | 已填预设参数 / Preliminary parameters filled | 复核容量、速度、等待时间；成本仍缺失。 |

## 优先填写顺序 / Recommended Fill Order

1. 复核 `road_edges_template.csv`  
   中文：已有 61 条道路连接草案，但长度/宽度/瓶颈标记需要确认。  
   English: 61 draft road edges exist, but length/width/bottleneck flags need confirmation.

2. 复核 `parking_zones_template.csv`  
   中文：已有 13 个停车区；西门/南门禁停、东南门允许、宿舍一楼停车规则均已用户确认；25号楼已更正为教学楼；剩余区域消防通道状态仍需复核。  
   English: 13 parking zones; west/south gate no-parking, southeast gate allowed, dorm first-floor parking all user-confirmed; building 25 corrected to teaching building; remaining fire-lane status still needs review.

3. `candidate_stops_template.csv`  
   中文：已有 14 个候选站点草案，但可停靠性仍需确认。  
   English: 14 draft candidate stops now exist, but feasibility still needs confirmation.

4. 复核 `network_nodes_template.csv`、`building_demand_template.csv`、`od_demand_scenarios_template.csv`  
   中文：这些已有一版，但需要确认是否符合校园实际。  
   English: These have draft content but need reality checks.

## 填表原则 / Fill Rules

- 中文：能从地图看出来的，`source_type` 填 `map_annotation`。
- English: For values read from the map, use `source_type = map_annotation`.
- 中文：你明确告诉我的，`source_type` 填 `user_annotation`。
- English: For values explicitly provided by the user, use `source_type = user_annotation`.
- 中文：推测出来的，`source_type` 填 `assumption`，并把 `confidence` 设为 `low` 或 `medium`。
- English: For inferred values, use `source_type = assumption`, and set `confidence` to `low` or `medium`.
- 中文：停车区、消防通道、站点可停靠性不能硬猜。
- English: Parking zones, fire lanes, and stop feasibility must not be guessed.
