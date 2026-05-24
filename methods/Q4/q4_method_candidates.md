# Q4 Method Candidate Pool

> Generated: 2026-05-24 22:39:11 +08:00  
> Status: BLOCKED FOR FINAL USE - Q4 must wait for frozen Q1-Q3 results.  
> Gate note: Q4 is a synthesis task, not an independent numerical model.

## 1. Subquestion Summary

- **Goal**: Write a one-page management recommendation explaining campus non-motorized capacity and persuading adoption of shuttle and road-network optimization.
- **Problem type**: data-analysis + evaluation + policy synthesis.
- **Required output**: one-page plain-language recommendation with capacity, benefits, and implementation logic.
- **Input data available**: problem parse, classification, preliminary assumptions, related paper analysis.
- **Dependencies**: Q1, Q2, Q3 final results must exist first.
- **Constraints**: no unsupported new numbers; language should be clear for university management.

## 2. Candidate Method Pool

### Candidate M1: Evidence-Traceability Recommendation Template [DRAFT-CHOSEN-PENDING-UPSTREAM]

- **Math idea**: Treat Q4 as a traceability transformation: each policy claim must cite one upstream result field from Q1, Q2, or Q3. The final recommendation is organized around capacity ceiling, safety improvement, travel-efficiency gain, shuttle alternative, and staged implementation.
- **Why it fits this subquestion**: It prevents overclaiming and keeps the one-page note anchored to model outputs.
- **Strengths**:
  - Very safe and auditable.
  - Fits the requirement for plain-language management communication.
- **Weaknesses**:
  - Cannot be completed before Q1-Q3 outputs are frozen.
  - Less rhetorically rich than a benefit-cost narrative unless results are strong.
- **Expected programmer/writer outputs**:
  - Result files: `paper/sections/q4_traceability_table.md`
  - Figures: optional one-page summary graphic after final results.
  - Metrics: every number has a source row from Q1-Q3.
- **Evaluation criteria**: No unsupported numerical claim; all recommendations map to upstream evidence.
- **Implementation difficulty**: easy
- **First-round priority**: high after Q1-Q3 freeze
- **Data requirements**: Q1 efficiency metrics, Q2 capacity, Q3 route/fleet/timetable, sensitivity ranges.
- **Literature support**: no independent method needed; relies on workflow traceability.
- **Estimated implementation time**: 1-2 hours after results freeze.
- **PoC script**: `methods/Q4/poc/m1_traceability_poc.py` - not runnable until upstream result tables exist.
- **Feasibility number**: BLOCKED - Q1-Q3 final result tables do not exist.
- **PoC verdict**: NOT RUN - wait for upstream results.

### Candidate M2: Policy Benefit-Cost And Staged Implementation Framing [DRAFT-BACKUP-PENDING-UPSTREAM]

- **Math idea**: Convert upstream model outputs into a qualitative or semi-quantitative benefit-cost matrix with safety, efficiency, accessibility, cost, and implementation difficulty. Recommendations are staged as immediate, medium-term, and long-term actions.
- **Why it fits this subquestion**: Management readers often need prioritization and implementation sequencing, not equations.
- **Strengths**:
  - Clear for decision makers.
  - Good for integrating Q1 traffic organization, Q2 capacity control, and Q3 shuttle operations.
- **Weaknesses**:
  - Can become subjective if not tied tightly to results.
  - Requires careful wording to avoid fake cost precision.
- **Expected programmer/writer outputs**:
  - Result files: `paper/sections/q4_policy_matrix.md`
  - Figures: `paper/figures/q4_governance_roadmap.png`
  - Metrics: benefit level, cost level, urgency, evidence source.
- **Evaluation criteria**: Every staged action has evidence and no invented budget/cost number.
- **Implementation difficulty**: easy-medium
- **First-round priority**: medium after Q1-Q3 freeze
- **Data requirements**: same as M1 plus management priorities if available.
- **Literature support**: Q3-7 equity/access framing; Q2/Q3 policy implications.
- **Estimated implementation time**: 2-3 hours after results freeze.
- **PoC script**: `methods/Q4/poc/m2_policy_matrix_poc.py` - not runnable until upstream result tables exist.
- **Feasibility number**: BLOCKED - Q1-Q3 final result tables do not exist.
- **PoC verdict**: NOT RUN - wait for upstream results.

## 3. Rejected Methods

| Method | Reason for Rejection |
|--------|---------------------|
| Independent Q4 numerical model | Q4 explicitly depends on Q1-Q3 and should not introduce new unsupported numbers. |
| Technical derivation-style section | Audience is management; output should be a one-page recommendation. |
| Writing Q4 now | Upstream results are missing, so capacity and benefit claims would be fabricated. |

## 4. Baseline Designation

- **Baseline**: M1 evidence-traceability recommendation.
- **Why this baseline**: It is the safest way to prevent unsupported policy claims.

## 5. First-Round Execution Recommendation

- **Implement first**: wait; do not write Q4 until Q1-Q3 result packages exist.
- **Reason**: Q4 numerical claims must trace to frozen outputs.
- **When to try others**: Use M2 after M1 traceability is complete if the final paper needs a stronger policy narrative.
- **What to look for in round 1**: Whether every capacity, improvement, fleet, and cost statement has a source.

## 6. Cross-Method Comparison Matrix

| Criterion | M1 Traceability | M2 Benefit-Cost |
|-----------|-----------------|-----------------|
| Interpretability | High | High |
| Data requirement satisfaction | Blocked | Blocked |
| Implementation complexity | Low | Medium |
| Literature support | Medium | Medium |
| Expected accuracy/fit | High if upstream results exist | Medium |
| Robustness potential | High | Medium |

## 7. Handoff

- **Next skill**: wait for Q1-Q3 final method and result packages, then use `solution-package-builder` / `paper-section-writer`.
- **Required inputs for next skill**:
  - Q1 final efficiency and diversion results.
  - Q2 final capacity and regional allocation results.
  - Q3 final route, stops, fleet, timetable, and cost results.
  - Robustness/sensitivity ranges and evidence traceability table.

