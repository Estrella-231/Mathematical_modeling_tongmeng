# 数据审计报告 / Data Audit Report

> 生成时间 / Generated: 2026-05-25 14:00:06 +08:00  
> 使用技能 / Skill: `data-auditor-cleaner`  
> 当前状态 / Status: **可用于 PoC 但不可最终定稿 / READY FOR POC WITH WARNINGS**  
> 中文说明：当前模板已通过结构审计，并已生成 `workspace/data/data_clean/` 下的 PoC 草案数据。它们可以用于候选方法的可行性脚本，但停车区、消防通道、站点可停靠性、道路宽度等仍需确认，不能直接作为最终论文实测数据。  
> English: The templates passed structural audit and PoC-ready draft data has been generated under `workspace/data/data_clean/`. These files can support candidate-method PoC scripts, but parking areas, fire-lane status, stop feasibility, and road widths still need confirmation before final paper claims.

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
| 上课作息时间 / Class schedule | `workspace/data/data_raw/class_schedule_from_user_image.csv` | 可以 / Yes | 中文：由用户提供图片人工转录，可用于下课流量释放窗口和接驳车调度时段。 English: Manually transcribed from the user-provided image; usable for class-transition flow windows and shuttle timetable periods. |
| 全校人数汇总 / Overall population summary | `workspace/data/data_raw/student_population_overall_from_dashboard.csv` | 可以 / Yes | 中文：从本地学生数据平台截图可清晰读取，可用于总需求规模约束。 English: Clearly readable from the local dashboard screenshot; usable as total demand-scale constraints. |
| 各学院本硕博人数 / College-level undergraduate-master-doctor counts | `workspace/data/data_raw/college_population_by_college_from_user_image_template.csv` | 暂不可直接建模 / Not yet model-ready | 中文：用户图片已登记，但柱状图没有精确数值标签，需要导出表格、悬浮值或高清带标签截图。 English: Source registered, but exact bar values are not visible; needs export, hover values, or a labeled high-resolution chart. |

## 2. 原始文件清单 / Raw File Inventory

中文：原始文件没有被修改。`浙师大地图.png` 已复制一份到 `workspace/data/data_raw/`，根目录原图仍保留；后续新增原始数据也应放入 `workspace/data/data_raw/`。

English: Raw sources remain unchanged. `浙师大地图.png` has been copied into `workspace/data/data_raw/` while the original root copy remains preserved; future raw data files should also be placed under `workspace/data/data_raw/`.

| 来源 / Source | 格式 / Format | 大小或尺寸 / Size or dimensions | 状态 / Status | 建模用途 / Modeling use |
|---|---|---|---|---|
| `A题-浙师大校园“微交通”系统的综合治理与优化设计.doc` | Word `.doc` | 17,408 bytes | 已解析 / Parsed earlier | 中文：题目文本和任务约束。 English: Problem statement and task constraints. |
| `workspace/extracted/problem_statement.txt` | Text | available | 可读 / Readable | 中文：提取后的题目文本。 English: Extracted problem text. |
| `workspace/data/data_raw/浙师大地图.png` | PNG | 3031 x 1704, 2,572,652 bytes | 可读；由根目录原图复制 / Readable; copied from root original | 中文：人工标注道路、建筑、区域的底图。 English: Base map for manual road/building/zone annotation. |
| `浙师大人数.png` | PNG | 2545 x 1392, 294,598 bytes | 可读 / Readable | 中文：确认数值后可作人口或需求代理。 English: Population or demand proxy after value confirmation. |
| `workspace/data/data_raw/浙师大人数.png` | PNG | 2545 x 1392, 294,598 bytes | 可读；由根目录原图复制 / Readable; copied from root original | 中文：学生数据平台截图，包含全校人数汇总和学院人数图来源背景。 English: Student data platform screenshot with overall totals and context for college-level population chart. |
| `workspace/data/data_raw/student_population_overall_from_dashboard.csv` | CSV | 14 rows, 8 columns | 可读；人工转录 / Readable; manually transcribed | 中文：全校学生与教职工汇总人数。 English: Overall student and staff population metrics. |
| `workspace/data/data_raw/college_population_by_college_from_user_image_template.csv` | CSV | template | 待填写 / Pending exact values | 中文：各学院本硕博人数模板，等待精确数值。 English: Template for exact college-level undergraduate/master/doctor counts. |
| `workspace/papers/*.pdf` | PDF | 16 files | 可用于文献分析 / Readable enough for literature analysis | 中文：方法参考，不是校园实测数据。 English: Method references, not direct campus data. |
| `workspace/papers/STD_*.md` | Markdown | 2 files | 可读 / Readable | 中文：标准约束摘要。 English: Standard-constraint summaries. |
| `workspace/data/data_raw/class_schedule_from_user_image.csv` | CSV | 13 rows, 10 columns | 可读；人工转录 / Readable; manually transcribed | 中文：上课作息时间表，可用于高峰时段与调度情景。 English: Class schedule, usable for peak-period and timetable scenarios. |

## 3. 方法所需数据覆盖情况 / Method Data Coverage

| 所需表格 / Required table | 服务问题 / Needed by | 当前状态 / Current status | 为什么重要 / Why it matters | 下一步 / Next action |
|---|---|---|---|---|
| `network_nodes.csv` | Q1, Q3 | 模板已有 48 行 / Template has 48 rows | 中文：定义建筑、交叉口、校门、站点、需求点。 English: Defines buildings, intersections, gates, stops, and demand nodes. | 需要复核后进入清洗数据 / Review before promotion to cleaned data. |
| `road_edges.csv` | Q1, Q3 | 已生成清洗草案 / Clean draft generated | 中文：用于路线、容量、饱和度、接驳车周期计算。 English: Needed for routing, capacity, saturation, and shuttle cycle time. | `workspace/data/data_clean/road_edges.csv`; 长度/宽度需敏感性分析。 |
| `od_demand_scenarios.csv` | Q1, Q3 | 模板已有 144 行情景假设 / Template has 144 scenario-assumption rows | 中文：用于交通流分配和接驳车需求。 English: Needed for flow assignment and shuttle demand. | 需要复核并做敏感性分析 / Review and sensitivity-test. |
| `parking_zones.csv` | Q2 | 已生成清洗草案 / Clean draft generated | 中文：用于计算非机动车/电动车承载力。 English: Needed for carrying-capacity calculation. | `workspace/data/data_clean/parking_zones.csv`; 仍有 pending/low-confidence 记录。 |
| `building_demand.csv` | Q2, Q3 | 模板已有 48 行需求代理 / Template has 48 demand-proxy rows | 中文：用于分配停车需求和接驳需求。 English: Needed to distribute parking and shuttle demand. | 需要复核；不是实测人数 / Review; not observed counts. |
| `candidate_stops.csv` | Q3 | 已生成清洗草案 / Clean draft generated | 中文：用于站点选择和覆盖率计算。 English: Needed for station selection and coverage. | `workspace/data/data_clean/candidate_stops.csv`; 全部 feasibility 仍待确认。 |
| `shuttle_params.csv` | Q3 | 已填 8 行预设参数 / 8 preliminary parameter rows filled | 中文：用于车辆数和发车间隔计算。 English: Needed for fleet and timetable calculation. | 需要复核；成本仍缺失 / Review needed; cost still missing. |
| `class_schedule_from_user_image.csv` | Q1, Q3 | 已提供 / Provided | 中文：用于识别下课/上课转换时段和接驳调度窗口。 English: Used to identify class-transition periods and shuttle dispatch windows. | 可进入清洗数据 / Can be promoted into cleaned data after validation. |
| `student_population_overall_from_dashboard.csv` | Q1, Q2, Q3 | 已提供 / Provided | 中文：可用于全校总需求规模校准。 English: Can calibrate overall demand scale. | 可进入清洗数据 / Can be promoted into cleaned data after validation. |
| `college_population_by_college_from_user_image_template.csv` | Q1, Q2, Q3 | 缺精确值 / Missing exact values | 中文：学院级需求权重需要精确本硕博人数。 English: College-level demand weights need exact undergraduate/master/doctor counts. | 需要导出数据或精确转录 / Needs data export or exact transcription. |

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
| `period_id`, `start_time`, `end_time`, `day_part_cn` | Q1/Q3 | 中文：来自用户提供的作息时间表图片，已人工转录。 English: From user-provided class schedule image, manually transcribed. | 已提供 / Provided |
| `metric_cn`, `value` | Q1/Q2/Q3 | 中文：来自本地 `浙师大人数.png` 截图，已人工转录全校汇总。 English: From local population screenshot, overall totals manually transcribed. | 已提供 / Provided |
| `college_name_cn`, `undergraduate_count`, `master_count`, `doctor_count` | Q1/Q2/Q3 | 中文：来自用户提供学院人数柱状图，但精确数值不可见。 English: From user-provided college population chart, but exact values are not visible. | 缺精确值 / Missing exact values |

## 5. 已生成模板 / Templates Generated

中文：以下文件只是**模板**，不是清洗后的数据。

English: These files are **templates**, not cleaned data.

| 模板 / Template | 用途 / Purpose |
|---|---|
| `workspace/data/data_templates/network_nodes_template.csv` | 中文：人工标注建筑、交叉口、校门、需求点。 English: Manual annotation of buildings, intersections, gates, and demand nodes. |
| `workspace/data/data_templates/road_edges_template.csv` | 中文：Q1/Q3 路由所需道路边表。 English: Manual road-edge table for Q1/Q3 routing. |
| `workspace/data/data_templates/od_demand_scenarios_template.csv` | 中文：Q1/Q3 情景需求表。 English: Scenario demand table for Q1/Q3. |
| `workspace/data/data_templates/parking_zones_template.csv` | 中文：Q2 停车区人工标注表。 English: User/manual parking-zone annotation for Q2. |
| `workspace/data/data_templates/parking_zones_fill_guide.md` | 中文：停车区表填写说明。 English: Fill guide for the parking-zone table. |
| `workspace/data/data_templates/building_demand_template.csv` | 中文：Q2/Q3 建筑需求代理表。 English: Building demand proxy table for Q2/Q3. |
| `workspace/data/data_templates/candidate_stops_template.csv` | 中文：Q3 接驳车候选站点表。 English: Candidate shuttle-stop table for Q3. |
| `workspace/data/data_templates/candidate_stops_fill_guide.md` | 中文：候选站点表填写说明。 English: Fill guide for the candidate stop table. |
| `workspace/data/data_templates/shuttle_params_template.csv` | 中文：Q3 接驳车运营参数表。 English: Shuttle operating parameter table for Q3. |
| `workspace/data/data_templates/source_manifest.csv` | 中文：来源状态清单。 English: Source-status manifest. |
| `workspace/data/data_templates/template_fill_status.md` | 中文：当前模板填写状态与优先补全顺序。 English: Current template fill status and priority order. |
| `workspace/data/data_clean/data_quality_audit.md` | 中文：本轮重新审计后的数据质量报告。 English: Data quality report from this rerun. |
| `workspace/data/data_raw/class_schedule_from_user_image.csv` | 中文：用户图片转录的作息时间原始表格。 English: Raw transcription of the user-provided class schedule image. |
| `workspace/data/data_raw/student_population_overall_from_dashboard.csv` | 中文：本地学生数据平台截图转录的全校汇总人数。 English: Overall population metrics transcribed from the local student dashboard screenshot. |
| `workspace/data/data_raw/college_population_by_college_from_user_image_template.csv` | 中文：各学院本硕博人数精确录入模板。 English: Exact-entry template for college-level undergraduate/master/doctor counts. |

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
| 作息时间由图片人工转录 / Class schedule manually transcribed from image | 低 / Low | Q1/Q3 | 中文：建议后续复核一遍节次时间，尤其是第9节和晚间节次。 English: Review the period times later, especially period 9 and evening periods. |
| 学院级柱状图无精确数字标签 / College-level chart has no exact numeric labels | 中 / Medium | Q1/Q2/Q3 | 中文：不能用柱高估读作为真实人数；需要平台导出或悬浮数值。 English: Do not use bar-height estimates as true counts; platform export or hover values are needed. |
| 路段边表仍为空 / Road-edge table is still empty | 高 / High | Q1/Q3 | 中文：没有道路边表，路网分流和接驳车路径 PoC 仍不能运行。 English: Without road edges, Q1/Q3 routing PoCs still cannot run. |
| 停车区草案置信度低 / Parking-zone draft has low confidence | 高 / High | Q2 | 中文：已有粗估草案，但面积、扣除面积和消防通道状态不能作为实测数据。 English: Draft estimates exist, but area, excluded area, and fire-lane status are not observed data. |
| 站点可停靠性未知 / Shuttle stop feasibility not known | 中-高 / Medium-high | Q3 | 中文：已有候选站点草案，但需要标注是否能停靠、干扰等级、覆盖建筑是否准确。 English: Draft candidate stops exist, but feasibility, interference level, and covered buildings must be confirmed. |

## 8. 最少需要你标注什么？ / Minimum User Annotation Needed

中文：为了让 PoC 脚本能跑起来，至少需要提供或标注以下内容。

English: To unblock PoC scripts, provide or mark the following at minimum.

| 项目 / Item | 最少需要 / Minimum needed | 填写位置 / Format |
|---|---|---|
| 关键建筑/节点 / Key buildings or nodes | 25号楼、16号楼、餐厅、宿舍组团、校门、主要交叉口 / Building 25, Building 16, canteens, dorm clusters, gates, major intersections | `network_nodes_template.csv` |
| 核心道路边 / Core road edges | 连接上述节点的主路，近似长度、宽度、方向 / Main roads linking the above nodes, approximate length, width, direction | `road_edges_template.csv` |
| 停车区 / Parking zones | 区域名称、近似面积、扣除面积、是否避开消防通道 / Area name, approximate area, excluded area, fire-lane status | `parking_zones_template.csv` |
| 候选接驳站点 / Candidate shuttle stops | 已有草案；需确认能否停靠、干扰等级、覆盖建筑 / Draft exists; confirm feasible yes/no, interference level, covered buildings | `candidate_stops_template.csv` |
| 需求假设 / Demand assumptions | 主要 OD 对在高峰期的低/中/高需求 / Peak-period low/mid/high demand between main OD pairs | `od_demand_scenarios_template.csv` |

## 9. 数据就绪判断 / Readiness Judgment

中文：目前数据还不能支持正式 PoC 或建模。原因不是没有方法，而是关键空间与需求字段缺失；继续建模会变成编造数据。

English: The data is not ready for formal PoC or modeling. The issue is not method choice, but missing spatial and demand fields; continuing would require fabricated data.

```json
{
  "data_audit_summary": {
    "overall_readiness": "ready_for_poc_with_warnings",
    "overall_readiness_cn": "可用于 PoC，但有警告",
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
  "recommended_next_action": "Use data_clean for method PoC scripts, while keeping Q2/Q3 final outputs blocked until parking-zone and stop feasibility fields are confirmed.",
  "recommended_next_action_cn": "用 data_clean 运行方法 PoC；但 Q2/Q3 的最终结果仍需等停车区和站点可行性确认后才能锁定。",
  "recommended_next_skill": "method-selector"
}
```
