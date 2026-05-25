# Paper Polish Report

> Polished at: 2026-05-25 16:35:00 +08:00  
> Skill: `paper-polisher`  
> Scope: `paper/sections/*.md`

## Polish Status

The section drafts have been language-polished and claim-calibrated, while preserving the numerical claims frozen in Q1-Q3 result packages.

Current status: **POLISHED_WITH_GAPS**

The remaining gaps are not language problems. They are evidence and packaging gaps:

| Item | Status | Required action |
|---|---|---|
| Q4 final gated package | Missing | Keep `paper/sections/q4.md` as a traceable synthesis draft until Q4 has its own method explanation, result analysis, and solution package. |
| Paper-ready figures | Missing | Generate/copy final figures under `paper/figures/` and run a render check before final QA. |
| Shuttle fleet/headway | Blocked | Keep `INVALID_UNCALIBRATED_DEMAND` until calibrated shuttle boarding demand is available. |
| Parking draft capacity | Conditional | Keep confirmed capacity and draft capacity separate. Do not merge `4325` into final implementable capacity. |

## Main Changes

| File | Change | Reason |
|---|---|---|
| `paper/sections/abstract.md` | Changed "安全性验证" to "安全风险筛查"; changed "停车点数量" to "站点数量"; softened "主要贡献/最终建议" wording. | Avoid overclaiming verification strength and improve contest-paper tone. |
| `paper/sections/q1.md` | Replaced "最终选取" with "选取"; changed "安全验证层" to "安全风险筛查层"; clarified that `E024` is a priority under current proxy data and should be field-verified. | Keep the conclusion tied to proxy data rather than field-measured congestion. |
| `paper/sections/q2.md` | Replaced "再引入" with "进一步引入"; changed "显著影响" to "明显影响". | Avoid statistical wording without a statistical test and smooth phrasing. |
| `paper/sections/q3.md` | Replaced "最终选取" with "选取"; changed "可由该环线服务" to "可由该环线覆盖". | Keep the selected shuttle plan as a spatial coverage draft, not a confirmed operating service. |
| `paper/sections/robustness.md` | Softened "更能反映" and "极度敏感"; kept robustness claims scoped to tested perturbations. | Match evidence strength and avoid rhetorical exaggeration. |
| `paper/sections/strengths_limitations.md` | Tightened the cross-question consistency paragraph. | Improve flow and remove unnecessary phrasing. |
| `paper/sections/conclusion.md` | Changed "模型状态明确为" to "模型状态保留为" for `INVALID_UNCALIBRATED_DEMAND`. | Emphasize that Q3 fleet sizing remains intentionally blocked, not finalized. |

## Claim Calibration

No unsupported numerical claims were added during polishing.

Downgraded or clarified claims:

| Original tendency | Polished stance |
|---|---|
| Safety "verification" for Q1 | Safety "risk screening" because conflict scores are proxy indicators, not field conflict counts. |
| Q3 route as a service plan | Q3 route as a coverage and route draft because stop feasibility and boarding demand remain unconfirmed. |
| Q2 sensitivity as "显著" | Q2 sensitivity as "明显" because no statistical significance test was performed. |
| Q3 fleet-size examples | Kept as appendix-only hypothetical cases; not final vehicle deployment. |

## Formula And Notation Check

The formulas in Q1-Q3 remain aligned with `planning/symbol_table.md` and the final method explanations:

| Section | Formula scope | Status |
|---|---|---|
| Q1 | Graph assignment, link flow aggregation, saturation proxy, conflict score | Consistent with symbol table. |
| Q2 | Effective parking area, zone capacity, confirmed/draft capacity, pressure ratio | Consistent with symbol table. |
| Q3 | Set-cover stop selection, route cycle time, demand-calibration guard | Consistent with symbol table; `F_3=INVALID_UNCALIBRATED_DEMAND` retained. |

## Remaining Author Attention

1. `paper/sections/q4.md` should not be treated as the final Q4 model section yet.
2. Figure references point to result folders, not final paper figure assets.
3. The paper has not yet been assembled into the provided `.docx` template.
4. A final `quality-assurance-auditor` pass should run after figure rendering and Word assembly.

## Handoff

Recommended next skill: `math-figure-generator` for paper-ready figures, then `quality-assurance-auditor`.
