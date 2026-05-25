# candidate_stops_template.csv 填写指南

> 更新时间: 2026-05-25 00:50:05 +08:00  
> 状态: 已生成候选站点草案；所有 `feasible = pending_confirm` 的行都需要人工确认。

## 这个表是干什么的？

`candidate_stops_template.csv` 不是最终站点表，而是“候选站点池”。Q3 的站点选址模型会从这些候选点里选出若干个正式接驳站。

一句话：先把“可能可以设站”的地方列出来，再用模型和人工约束筛掉不合适的。

## 每一列怎么填？

| 列名 | 怎么填 | 示例 |
|---|---|---|
| `stop_id` | 候选站编号，自己编，保持唯一 | `ST01` |
| `node_id` | 对应 `network_nodes_template.csv` 里的节点编号 | `N001` |
| `name` | 候选站中文名 | `北1门商业街接驳点` |
| `x`, `y` | 地图像素坐标，直接沿用节点坐标 | `858`, `130` |
| `feasible` | 是否能安全停靠。未知就填 `pending_confirm` | `yes` / `no` / `pending_confirm` |
| `interference_level` | 对道路通行干扰程度。未知就填 `unknown` | `low` / `medium` / `high` / `unknown` |
| `covered_buildings` | 这个站覆盖哪些节点，用分号隔开 | `N001;N018;N019` |
| `service_radius_m` | 默认服务半径，先用 300m | `300` |
| `source_type` | 来源类型 | `map_annotation` / `user_annotation` / `assumption` |
| `source_detail` | 为什么设这个候选站 | `基于北1门和商业街设置` |
| `confidence` | 置信度 | `high` / `medium` / `low` |
| `notes` | 需要复核的事项 | `需确认是否有安全停靠空间` |

## 你需要重点确认什么？

对每一行，主要看三件事：

1. 这个地方能不能停一辆 10-15 座接驳车？
2. 停车上下客会不会堵住主干道、消防通道、校门口？
3. 这个站点是否真的服务了附近宿舍、教学楼、食堂或校门？

如果能停，把 `feasible` 改成 `yes`。如果明显不能停，改成 `no`，并在 `notes` 写原因。拿不准就保留 `pending_confirm`。

## 当前草案的含义

我已经根据 `network_nodes_template.csv` 生成 14 个候选站点，覆盖：

- 校门：北1门、南门、西门
- 宿舍：桂苑公寓、东区宿舍群、桃源楼区
- 食堂：桂苑食堂、杏园食堂、桃源食堂
- 教学核心：16号楼、25号楼、数计学院、人文学院周边
- 公共节点：孔子像中心路口、东体育场、行政中心医院

这些站点只是“候选”，不是最终方案。

