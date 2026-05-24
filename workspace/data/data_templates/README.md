# Data Annotation Templates

These CSV files are templates, not cleaned data. Fill them only with values that can be traced to a source:

- `source_type = map_annotation`: read from `浙师大地图.png`.
- `source_type = population_image`: read from `浙师大人数.png`.
- `source_type = problem_statement`: stated in the problem.
- `source_type = standard_summary`: from local `STD_*.md` summaries.
- `source_type = user_annotation`: provided or confirmed by the user.
- `source_type = assumption`: modeler assumption; must be sensitivity-tested.

Do not fill parking zones, fire lanes, or stop feasibility unless they are visually annotated or confirmed.

