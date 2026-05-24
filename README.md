# Mathematical Modeling — 浙师大校园"微交通"系统综合整治与优化设计

2026 年"同梦杯"数学建模竞赛

## 项目结构

```
├── 浙师大地图.png                    # 校园地图
├── A题-浙师大校园"微交通"系统的综合整治与优化设计.doc  # 赛题原题
├── 附件1."同梦杯"数学建模竞赛论文模板.docx             # 论文模板
│
├── planning/                         # 规划与解析
│   ├── classification/               # 问题分类
│   ├── parse/                        # 问题解析
│   ├── model_assumptions.md          # 模型假设
│   ├── symbol_table.md               # 符号表
│   └── progress_dashboard.md         # 进度看板
│
├── methods/                          # 方法池
│   ├── Q1/q1_method_candidates.md    # Q1 路网分流方法候选
│   ├── Q2/q2_method_candidates.md    # Q2 停车容量方法候选
│   ├── Q3/q3_method_candidates.md    # Q3 接驳车调度方法候选
│   ├── Q4/q4_method_candidates.md    # Q4 综合评价方法候选
│   └── method_pool_summary.md        # 方法池汇总
│
└── workspace/                        # 工作空间
    ├── papers/                       # 参考文献(16篇论文PDF+2份标准参考)
    │   ├── Q1_*                      # 路网分流/人车混行相关
    │   ├── Q2_*                      # 非机动车停车容量相关
    │   ├── Q3_*                      # 接驳车路线/调度相关
    │   ├── STD_*                     # 标准参考(G B/T 51439, GB 50016)
    │   └── related_paper_analysis.md # 文献分析报告
    ├── code/scripts/                 # 代码脚本
    ├── data/                         # 数据(原始/清洗/模板)
    └── problem/                      # 问题分类与解析结果
```

## 四问对应

| 问题 | 内容 | 关键方法方向 |
|------|------|-------------|
| Q1 | 路网分流/人车混行交通组织 | 元胞自动机、混合流网络模型、Wardrop均衡 |
| Q2 | 电动车/非机动车停车容量评估 | 停车需求预测、容量分配优化、模糊评价 |
| Q3 | 接驳车路线优化/站点选址/调度 | MIP、Benders分解、蚁群算法、Agent仿真 |
| Q4 | 多目标综合优化与评价 | TOPSIS、层次分析、多目标规划 |

## 硬约束

- GB/T 51439-2021: 人行道/非机动车道最小宽度、过街间距≤300m、停车服务半径≤100m
- GB 50016-2014: 消防车道净宽≥4m、转弯半径9-20m、回车场≥12×12m
