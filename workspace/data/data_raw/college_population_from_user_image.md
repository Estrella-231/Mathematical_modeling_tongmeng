# 各学院本硕博学生人数图 / College-Level Student Population Chart

> 来源 / Source: 用户在聊天中提供的“各学院 本-硕-博 学生人数”柱状图。  
> Source detail: User-provided chart image in chat.  
> 数据来源文字 / Source text in chart: 浙江师范大学主数据平台 | 今日。  
> 保存时间 / Saved: 2026-05-25 00:00:37 +08:00  
> 状态 / Status: image source registered; exact per-college values need confirmation.

## 已保存内容 / Saved Items

| 文件 | 说明 |
|------|------|
| `workspace/data/data_raw/浙师大人数.png` | 本地已有学生数据平台截图，已复制进 `data_raw`。 |
| `workspace/data/data_raw/student_population_overall_from_dashboard.csv` | 从本地截图可清晰读取的全校汇总人数。 |
| `workspace/data/data_raw/college_population_by_college_from_user_image_template.csv` | 学院级本硕博人数录入模板，等待精确数值。 |

## 为什么学院级表先用模板 / Why The College Table Is A Template

中文：你发的柱状图能看出学院类别和本硕博堆叠结构，但柱子上没有精确数值标签。直接按柱高估读会把近似数当成真实数据，后面做 OD 需求和停车/接驳需求会出错。因此我先保存来源和模板，等你提供平台导出的表格、鼠标悬浮值，或更清晰带数值的图后，再填入精确人数。

English: The chart shows college categories and stacked undergraduate/master/doctor structure, but it does not display exact numeric labels on the bars. Estimating counts from bar height would turn approximations into false data. Therefore, the source and template are saved first; exact values should be filled after receiving a platform export, hover values, or a clearer chart with labels.

## 建模用途 / Modeling Use

- 中文：学院级人数可作为 Q1/Q2/Q3 的建筑或学院需求权重，用于估计上下课 OD 需求、停车需求和接驳车潜在客流。
- English: College-level population can be used as demand weights for Q1/Q2/Q3, supporting OD demand, parking demand, and shuttle ridership estimates.

## 需要补充 / Needed Next

请尽量提供以下任一种：

1. 数据平台导出的 Excel/CSV。
2. 每个学院柱子的鼠标悬浮数值。
3. 带数值标签的高清截图。
4. 允许我们用近似读数，并在模型中把它标为低置信度估计值。

