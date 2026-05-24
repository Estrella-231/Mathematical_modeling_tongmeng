# 数据审计报告 / Data Audit Report

> 生成时间 / Generated: 2026-05-24 22:56:49 +08:00  
> 使用技能 / Skill: `data-auditor-cleaner`  
> 当前状态 / Status: **阻塞 / BLOCKED**  
> 中文说明：目前已经完成“数据来源审计”和“数据标注模板”创建，但还不能生成清洗后的建模数据，因为停车区、消防通道、道路边表、候选站点等空间数据尚未人工标注或确认。  
> English: Source audit and annotation templates are ready, but cleaned modeling data cannot be produced until manual spatial annotations are supplied.

## 1. 核心回答：数据从哪里来？ / Key Answer: Where Would The Data Come From?

中文：当前工作区**没有**已确认的停车区、消防通道、接驳车站点、详细路段边表等数据。这些字段不能凭空生成，也不能从题面自动推断。

English: The current workspace does **not** contain confirmed parking-zone, fire-lane, shuttle-stop, or detailed road-edge data. These fields must not be invented.

| 数据类型 / Data type | 当前来源 / Current source | 现在能否使用 / Can use now? | 说明 / Notes |
|---|---|---|---|
| 题目要求与高峰时段假设 / Problem requirements and peak-period assumptions | `workspace/problem/problem-parser/problem_parse.json` | 可以 / Yes | 中文：提供建模任务、输出要求、高峰时段、车辆参数示例。 English: Provides tasks, outputs, peak periods, and example vehicle parameters. |
| 题目分类与方法需求 / Problem classification and method requirements | `workspace/problem/problem-classifier/problem_classification.json`, `methods/method_pool_summary.md` | 可以 / Yes | 中文：定义 Q1-Q3 PoC 所需字段。 English: Defines required fields for Q1-Q3 PoCs. |
| 校园视觉布局 / Campus visual layout | `浙师大地图.png` | 部分可用 / Partial | 中文：可用于人工提取建筑、节点、道路、路线；不能自动识别合法停车区。 English: Supports manual extraction of buildings, nodes, roads, and routes; it does not automatically identify legal parking areas. |
| 人数/规模代理 / Population or scale proxy | `浙师大人数.png` | 部分可用 / Partial | 中文：截图数值需要人工读取并确认后，才能作为需求代理。 English: Screenshot values must be manually read and confirmed before use as demand proxies. |
| 文献与标准 / Literature and standards | `workspace/papers/related_paper_analysis.md`, `STD_*.md` | 可用于参数和约束 / Yes for parameters and constraints | 中文：可用于服务半径、消防通道硬约束、方法依据。 English: Can justify service radius, fire-lane hard constraints, and method choices. |
| 停车区 / Parking zones | 未提供 / Not provided | 不可用 / No | 中文：必须由你确认或人工标注。 English: Must be manually annotated or confirmed by the user. |
| 消防通道/应急区域 / Fire lanes or emergency areas | 未提供几何位置 / Not provided as geometry | 不可用 / No | 中文：标准给了约束，但校园内具体消防通道位置未知。 English: Standards give constraints, but actual campus fire-lane locations are unknown. |
| 接驳车候选站点 / Shuttle candidate stops | 未提供 / Not provided | 不可用 / No | 中文：需要在地图上标出，并判断是否能安全停靠。 English: Must be marked on the map and checked for feasible stopping. |
| 道路宽度和精确长度 / Road width and exact length | 未提供表格 / Not provided as table | 不可用 / No | 中文：只有确定比例尺或测量规则后，才能从地图估算。 English: Can be estimated from the map only if a scale or measurement rule is defined. |
| OD 需求流量 / OD demand flows | 未实测 / Not measured | 不可用 / No | 中文：只能根据建筑功能、人数、时段做情景估计，并标注为“假设值”。 English: Must be scenario-estimated from building function and population; should be labeled as assumed. |

## 2. 原始文件清单 / Raw File Inventory

中文：原始文件没有被修改。现有附件目前位于工作区根目录或 `workspace/papers/`；后续新增原始数据应放入 `workspace/data/data_raw/`。

English: Raw sources remain unchanged. Existing attachments are currently in the workspace root or `workspace/papers/`; future raw data files should be placed under `workspace/data/data_raw/`.

| 来源 / Source | 格式 / Format | 大小或尺寸 / Size or dimensions | 状态 / Status | 建模用途 / Modeling use |
|---|---|---|---|---|
| `A题-浙师大校园“微交通”系统的综合治理与优化设计.doc` | Word `.doc` | 17,408 bytes | 已解析 / Parsed earlier | 中文：题目文本和任务约束。 English: Problem statement and task constraints. |
| `workspace/extracted/problem_statement.txt` | Text | available | 可读 / Readable | 中文：提取后的题目文本。 English: Extracted problem text. |
| `浙师大地图.png` | PNG | 3031 x 1704, 2,572,652 bytes | 可读 / Readable | 中文：人工标注道路、建筑、区域的底图。 English: Base map for manual road/building/zone annotation. |
| `浙师大人数.png` | PNG | 2545 x 1392, 294,598 bytes | 可读 / Readable | 中文：确认数值后可作人口或需求代理。 English: Population or demand proxy after value confirmation. |
| `workspace/papers/*.pdf` | PDF | 16 files | 可用于文献分析 / Readable enough for literature analysis | 中文：方法参考，不是校园实测数据。 English: Method references, not direct campus data. |
| `workspace/papers/STD_*.md` | Markdown | 2 files | 可读 / Readable | 中文：标准约束摘要。 English: Standard-constraint summaries. |

## 3. 方法所需数据覆盖情况 / Method Data Coverage

| 所需表格 / Required table | 服务问题 / Needed by | 当前状态 / Current status | 为什么重要 / Why it matters | 下一步 / Next action |
|---|---|---|---|---|
| `network_nodes.csv` | Q1, Q3 | 缺失 / Missing | 中文：定义建筑、交叉口、校门、站点、需求点。 English: Defines buildings, intersections, gates, stops, and demand nodes. | 从地图标注 / Annotate from map. |
| `road_edges.csv` | Q1, Q3 | 缺失 / Missing | 中文：用于路线、容量、饱和度、接驳车周期计算。 English: Needed for routing, capacity, saturation, and shuttle cycle time. | 标注道路并估计长度/宽度 / Annotate roads and estimate length/width. |
| `od_demand_scenarios.csv` | Q1, Q3 | 缺失 / Missing | 中文：用于交通流分配和接驳车需求。 English: Needed for flow assignment and shuttle demand. | 根据人数代理和高峰假设构建 / Build from population proxy and peak assumptions. |
| `parking_zones.csv` | Q2 | 缺失 / Missing | 中文：用于计算非机动车/电动车承载力。 English: Needed for carrying-capacity calculation. | 需要你或人工标注 / User/manual annotation required. |
| `building_demand.csv` | Q2, Q3 | 缺失 / Missing | 中文：用于分配停车需求和接驳需求。 English: Needed to distribute parking and shuttle demand. | 提取/确认建筑列表与人数代理 / Extract or confirm building list and population proxies. |
| `candidate_stops.csv` | Q3 | 缺失 / Missing | 中文：用于站点选择和覆盖率计算。 English: Needed for station selection and coverage. | 需要你或人工标注 / User/manual annotation required. |
| `shuttle_params.csv` | Q3 | 缺失 / Missing | 中文：用于车辆数和发车间隔计算。 English: Needed for fleet and timetable calculation. | 可在确认后采用题面示例参数 / Can use problem examples after confirmation. |

## 4. 字段审计与来源规则 / Field Audit And Source Rules

### 4.1 路网字段 / Road Network Fields

| 字段 / Field | 服务问题 / Required by | 来源规则 / Source rule | 当前可用性 / Current readiness |
|---|---|---|---|
| `node_id`, `name`, `type`, `x`, `y`, `zone` | Q1/Q3 | 中文：从 `浙师大地图.png` 人工标注；坐标可先用图片像素或比例尺坐标。 English: Manual annotation from the map; coordinates may be image pixels or scaled map coordinates. | 缺失 / Missing |
| `edge_id`, `from_node`, `to_node`, `length_m`, `width_m`, `direction` | Q1/Q3 | 中文：人工描路；长度和宽度需要比例尺或有记录的估计规则。 English: Manual road tracing; length/width require scale or documented estimate. | 缺失 / Missing |
| `passable_modes`, `bottleneck_flag` | Q1/Q3 | 中文：地图判断 + 领域判断；应标成估计值。 English: Map plus domain judgment; should be marked as estimated. | 缺失 / Missing |

### 4.2 停车承载力字段 / Parking Capacity Fields

| 字段 / Field | 服务问题 / Required by | 来源规则 / Source rule | 当前可用性 / Current readiness |
|---|---|---|---|
| `zone_id`, `name`, `area_m2` | Q2 | 中文：必须人工圈定或由你确认；不能从当前文件安全自动推断。 English: Must be manually marked or confirmed; cannot be safely inferred from current files. | 缺失 / Missing |
| `excluded_area_m2`, `fire_lane_clear` | Q2 | 中文：需要标注消防通道、入口、道路净空等；标准只给约束，不给校园实际位置。 English: Needs campus fire-lane, entrance, and road-clearance annotation; standards only give constraints, not locations. | 缺失 / Missing |
| `effective_area_m2` | Q2 | 中文：由 `area_m2 - excluded_area_m2` 推出；目前不能填。 English: Derived after `area_m2 - excluded_area_m2`; cannot be filled yet. | 缺失 / Missing |
| `nearest_building` | Q2/Q3 | 中文：由已标注建筑和区域坐标计算。 English: Derived from annotated building and zone coordinates. | 缺失 / Missing |

### 4.3 需求与接驳车字段 / Demand And Shuttle Fields

| 字段 / Field | 服务问题 / Required by | 来源规则 / Source rule | 当前可用性 / Current readiness |
|---|---|---|---|
| `population_proxy`, `peak_period_weight` | Q1/Q2/Q3 | 中文：来自 `浙师大人数.png` 加建模假设；截图数值需确认。 English: From population screenshot plus assumptions; screenshot values need confirmation. | 缺失 / Missing |
| `demand_low`, `demand_mid`, `demand_high` | Q1/Q3 | 中文：情景假设值，必须标注为“假设”，不能说成实测。 English: Derived scenario values; must be labeled as assumed, not observed. | 缺失 / Missing |
| `vehicle_capacity`, `speed_kmh`, `dwell_time_min`, `max_wait_min`, `cost_per_km` | Q3 | 中文：题面示例 + 合理假设；最好由你确认。 English: Problem examples plus reasonable assumptions; user confirmation preferred. | 缺失 / Missing |

## 5. 已生成模板 / Templates Generated

中文：以下文件只是**模板**，不是清洗后的数据。

English: These files are **templates**, not cleaned data.

| 模板 / Template | 用途 / Purpose |
|---|---|
| `workspace/data/data_templates/network_nodes_template.csv` | 中文：人工标注建筑、交叉口、校门、需求点。 English: Manual annotation of buildings, intersections, gates, and demand nodes. |
| `workspace/data/data_templates/road_edges_template.csv` | 中文：Q1/Q3 路由所需道路边表。 English: Manual road-edge table for Q1/Q3 routing. |
| `workspace/data/data_templates/od_demand_scenarios_template.csv` | 中文：Q1/Q3 情景需求表。 English: Scenario demand table for Q1/Q3. |
| `workspace/data/data_templates/parking_zones_template.csv` | 中文：Q2 停车区人工标注表。 English: User/manual parking-zone annotation for Q2. |
| `workspace/data/data_templates/building_demand_template.csv` | 中文：Q2/Q3 建筑需求代理表。 English: Building demand proxy table for Q2/Q3. |
| `workspace/data/data_templates/candidate_stops_template.csv` | 中文：Q3 接驳车候选站点表。 English: Candidate shuttle-stop table for Q3. |
| `workspace/data/data_templates/shuttle_params_template.csv` | 中文：Q3 接驳车运营参数表。 English: Shuttle operating parameter table for Q3. |
| `workspace/data/data_templates/source_manifest.csv` | 中文：来源状态清单。 English: Source-status manifest. |

## 6. 清洗动作 / Cleaning Actions

中文：因为缺少原始表格数据，本轮没有做数值清洗、删除、填补或标准化。

English: No numeric cleaning, deletion, imputation, or standardization was performed because required raw tables do not exist.

| 动作 / Action | 对象 / Target | 状态 / Status | 原因 / Reason |
|---|---|---|---|
| 保留原始文件 / Preserve raw files | 根目录附件和 `workspace/papers/` | 已完成 / Done | 中文：没有覆盖任何源文件。 English: No source file was overwritten. |
| 创建数据目录 / Create data directories | `workspace/data/data_raw`, `workspace/data/data_clean`, `workspace/data/data_templates` | 已完成 / Done | 中文：准备数据审计流程。 English: Prepare audit workflow. |
| 创建字段模板 / Create schema templates | `workspace/data/data_templates/*.csv` | 已完成 / Done | 中文：便于后续可追溯人工标注。 English: Enable traceable manual annotation. |
| 生成清洗数据 / Produce cleaned data | `workspace/data/data_clean/` | 阻塞 / Blocked | 中文：否则就要编造停车区、消防通道或需求。 English: Would require inventing parking zones, fire lanes, or demand. |

## 7. 数据质量风险 / Data Quality Risks

| 风险 / Risk | 严重程度 / Severity | 影响问题 / Affected subquestions | 缓解办法 / Mitigation |
|---|---|---|---|
| 未提供停车区 / Parking zones are not provided | 高 / High | Q2 | 中文：计算容量前必须人工标注或确认。 English: User/manual annotation required before capacity computation. |
| 消防通道几何位置未知 / Fire-lane geometry is unknown | 高 / High | Q2/Q3 | 中文：需要人工标出禁停与应急通道；标准只作为约束。 English: Mark no-parking and emergency corridors manually; use standards as constraints. |
| 道路长度和宽度未表格化 / Road lengths and widths are not tabulated | 高 / High | Q1/Q3 | 中文：需要依据比例尺从地图提取，或采用有记录的估计。 English: Extract from map with scale or use documented estimates. |
| OD 需求未实测 / OD demand is not measured | 高 / High | Q1/Q3 | 中文：只能使用情景假设和敏感性分析，不能称为观测流量。 English: Use scenario assumptions and sensitivity tests; do not call them observed flows. |
| 人数截图尚未转录 / Population screenshot values not yet transcribed | 中 / Medium | Q1/Q2/Q3 | 中文：需要从 `浙师大人数.png` 人工读取并确认。 English: Manually read and confirm values from the screenshot. |
| 站点可停靠性未知 / Shuttle stop feasibility not known | 高 / High | Q3 | 中文：需要标注是否能停靠、干扰等级、覆盖建筑。 English: User/manual annotation for feasibility, interference level, and covered buildings. |

## 8. 最少需要你标注什么？ / Minimum User Annotation Needed

中文：为了让 PoC 脚本能跑起来，至少需要提供或标注以下内容。

English: To unblock PoC scripts, provide or mark the following at minimum.

| 项目 / Item | 最少需要 / Minimum needed | 填写位置 / Format |
|---|---|---|
| 关键建筑/节点 / Key buildings or nodes | 25号楼、16号楼、餐厅、宿舍组团、校门、主要交叉口 / Building 25, Building 16, canteens, dorm clusters, gates, major intersections | `network_nodes_template.csv` |
| 核心道路边 / Core road edges | 连接上述节点的主路，近似长度、宽度、方向 / Main roads linking the above nodes, approximate length, width, direction | `road_edges_template.csv` |
| 停车区 / Parking zones | 区域名称、近似面积、扣除面积、是否避开消防通道 / Area name, approximate area, excluded area, fire-lane status | `parking_zones_template.csv` |
| 候选接驳站点 / Candidate shuttle stops | 站点名称、附近节点、能否停靠、干扰等级 / Stop name, nearby node, feasible yes/no, interference level | `candidate_stops_template.csv` |
| 需求假设 / Demand assumptions | 主要 OD 对在高峰期的低/中/高需求 / Peak-period low/mid/high demand between main OD pairs | `od_demand_scenarios_template.csv` |

## 9. 数据就绪判断 / Readiness Judgment

中文：目前数据还不能支持正式 PoC 或建模。原因不是没有方法，而是关键空间与需求字段缺失；继续建模会变成编造数据。

English: The data is not ready for formal PoC or modeling. The issue is not method choice, but missing spatial and demand fields; continuing would require fabricated data.

```json
{
  "data_audit_summary": {
    "overall_readiness": "blocked",
    "overall_readiness_cn": "阻塞",
    "reason": "The workspace contains problem text, map image, population image, papers, and standards, but does not contain confirmed spatial tables for parking zones, fire lanes, road edges, candidate stops, or OD demand.",
    "reason_cn": "工作区已有题目文本、地图图片、人数截图、论文和标准摘要，但没有已确认的停车区、消防通道、路段边表、候选站点或 OD 需求表。",
    "raw_files_preserved": true,
    "templates_generated": true
  },
  "method_data_coverage": [
    {
      "required_field": "parking_zones",
      "required_field_cn": "停车区",
      "matched_field": null,
      "status": "missing",
      "status_cn": "缺失",
      "risk": "cannot compute Q2 carrying capacity without user/manual annotation",
      "risk_cn": "没有用户或人工标注，无法计算 Q2 承载力。"
    },
    {
      "required_field": "road_edges",
      "required_field_cn": "道路边表",
      "matched_field": null,
      "status": "missing",
      "status_cn": "缺失",
      "risk": "cannot run Q1/Q3 routing PoCs",
      "risk_cn": "没有道路边表，无法运行 Q1/Q3 路由 PoC。"
    },
    {
      "required_field": "candidate_stops",
      "required_field_cn": "候选接驳站点",
      "matched_field": null,
      "status": "missing",
      "status_cn": "缺失",
      "risk": "cannot run Q3 stop-location PoC",
      "risk_cn": "没有候选站点，无法运行 Q3 站点选址 PoC。"
    },
    {
      "required_field": "od_demand_scenarios",
      "required_field_cn": "OD 需求情景",
      "matched_field": null,
      "status": "missing",
      "status_cn": "缺失",
      "risk": "cannot compute traffic assignment, parking pressure, or shuttle fleet size",
      "risk_cn": "没有 OD 需求，无法计算交通分配、停车压力或接驳车投放量。"
    }
  ],
  "recommended_next_action": "Complete manual annotation templates, then rerun data-auditor-cleaner to create cleaned data and PoC-ready slices.",
  "recommended_next_action_cn": "先补全人工标注模板，然后重新运行 data-auditor-cleaner，生成清洗数据和 PoC 可用数据切片。",
  "recommended_next_skill": "data-auditor-cleaner"
}
```

