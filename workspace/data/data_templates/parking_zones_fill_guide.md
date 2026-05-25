# parking_zones_template.csv 填写指南

> 更新时间: 2026-05-25（用户确认更新）  
> 状态: 已有 13 个停车区；其中 3 个禁止停车（西门 PZ012、南门/大门 PZ011）；10 个可用停车区；宿舍楼（PZ001/PZ002/PZ007）已确认一楼用于停车，面积已更新为室内+室外合计；25 号楼为教学楼（PZ008），不适用宿舍一楼规则；东南门（PZ013）已确认允许停车。

## 这个表是干什么的？

`parking_zones_template.csv` 用来支持 Q2 的“电动车/非机动车环境承载力”计算。每一行代表一个可能允许停车的区域。

它不是最终容量表。现在里面的面积是低置信度估计，不能直接当作实测数据写进论文。

## 每一列怎么看？

| 列名 | 含义 | 现在怎么处理 |
|---|---|---|
| `zone_id` | 停车区编号 | 保持唯一即可 |
| `name` | 停车区名称 | 看是否符合校园实际叫法 |
| `area_m2` | 估计总面积 | 需要你按地图/现场确认 |
| `excluded_area_m2` | 需要扣除的面积 | 消防通道、出入口、人行通道、绿化等 |
| `effective_area_m2` | 可用停车面积 | 理论上等于 `area_m2 - excluded_area_m2` |
| `nearest_building` | 最近服务节点 | 对应 `network_nodes_template.csv` |
| `fire_lane_clear` | 是否避开消防通道 | 现在统一是 `pending_confirm` |
| `service_radius_m` | 服务半径 | 可先用 50-120m，后续统一校准 |
| `source_type` | 来源 | 当前为 `assumption` |
| `confidence` | 置信度 | 当前统一为 `low` |
| `notes` | 风险说明 | 记录需要确认的内容 |

## 你最需要确认的三件事

1. 这个区域是否真的允许停电动车？
2. 停车是否会占用消防通道、楼宇出入口或主干道？
3. 面积估计是否离谱，是否需要改大/改小？

确认后可以这样改：

- 如果确认可停车且避开消防通道：`fire_lane_clear = yes`，`confidence = medium` 或 `high`。
- 如果不能停车：`fire_lane_clear = no`，并在 `notes` 写明原因。
- 如果面积不确定：保留 `confidence = low`，后续做敏感性分析。

