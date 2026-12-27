import sys,pathlib
from chapters import CHAPTERS
R=pathlib.Path(__file__).resolve().parents[1]/'docs/tutorials';R.mkdir(parents=True,exist_ok=True)
info={
'debt':('Technical debt repayment','Compare effort saved with repayment effort; identify break-even and the effect of usage frequency.','Set principal to 30 and avoided effort to 4. Step to release 8; net savings should be 2 hours. Set avoided effort to zero and explain why repayment no longer breaks even.','For n releases: avoided effort = n × interest; net benefit = n × interest − principal. No discounting, uncertainty, growth, or failure costs are included.'),
'migration':('Migration batches and coexistence','Reason about incremental replacement and temporary legacy operating costs.','Compare batches of 1, 2, and 4 for 12 modules. Explain which costs are excluded before recommending a batch size.','After release t: remaining = max(0, modules − t × batch). Cost is summed over remaining legacy modules after each release; modules are assumed equally costly.'),
'evolution':('Evolution and complexity','Distinguish a computed trend from empirical evidence for evolution laws.','Set growth below, equal to, and above maintenance reduction. Predict whether complexity decreases, stays level, or increases.','x(t+1) = max(0, x(t) + growth − repair). Synthetic units; no calibration or stochastic effects.'),
'availability':('Availability and recovery','Separate the contribution of failure frequency from restoration time.','Start with uptime 99 and downtime 1. Verify 99%. Step through recovery improvements and explain why 100% in the idealized endpoint is not a realistic operational guarantee.','A = uptime/(uptime + downtime). At step t, downtime is multiplied by (1 − t/12). The model assumes stationary alternating up/down periods.'),
'coupling':('Coupling and abstractness','Compute I, A, and D while handling undefined ratios.','Reproduce Ca=8, Ce=2, abstract=3, total=4: I=0.2, A=0.75, D=0.05. Then set both dependency counts to zero.','I = Ce/(Ca+Ce), A = abstract/total, D = |A+I−1|. Each step adds one hypothetical outgoing dependency; this is a scenario, not a recommendation.'),
'refactoring':('Behavior-preserving restructuring','Trace two implementations and recognize the limits of example-based equivalence.','Test below, at, and above the threshold. Compare the output before and after extracting the discount function. Explain floating-point tolerance and where a currency-rounding contract belongs.','Both implementations apply the same conditional discount. A tolerance of 1e−9 handles floating-point arithmetic; this is not formal verification.'),
'process':('Change-control animation','Trace a maintenance request through branching review and validation states.','Set risk to 5 to request expanded impact review. Set validation to 0 and advance through the model; a release must remain blocked.','A deterministic state sequence branches at impact review and validation. Inputs are supplied judgments, not an automated risk estimator.'),
'slice':('Backward slicing animation','Follow data dependencies from an output criterion.','Compare total and label criteria. Explain why currency belongs to the label slice but not the numeric total in this specific model.','Breadth-first backward reachability on a supplied dependency graph. Each step reveals one newly reached variable. Real slicing also requires control dependencies and language semantics.'),
'review':('Inspection rates','Calculate defect density and detection rate without confusing them with remaining defects.','Verify 12 defects / 600 lines = 20 defects/KLOC and 12 / 6 hours = 2 defects/person-hour. Explain why comparing teams by this rate is unsafe.','Density = 1000 × confirmed defects / reviewed lines; rate = defects / person-hours. The animated finding sequence is synthetic, spread evenly across 12 steps.'),
'carbon':('Carbon intensity explorer','Compute operational, embodied, and per-transaction emissions with consistent units.','Verify 2 kWh × 300 g/kWh + 100 g, divided by 1000 transactions = 0.7 g/transaction. Step to 60% energy reduction and explain why embodied allocation remains.','SCI = (E × I + M)/R. At step t, energy = E × (1 − 0.05t). Boundaries and embodied allocation are assumed, not estimated by the widget.')}
for lab,(title,obj,experiment,model) in info.items():
 cs=[c for c in CHAPTERS if c['lab']==lab]
 text=f'# {title}\n\n## Objective\n\n{obj}\n\n## Theory and assumptions\n\n{model}\n\n**Added teaching model:** inputs are illustrative. No chart displays measured study results.\n\n<maintenance-lab mode="{lab}"></maintenance-lab>\n\n## Guided experiment\n\n{experiment}\n\nUse **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.\n\n## Explain your result\n\nWhat changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.\n\n## Knowledge check\n\n<course-quiz chapter="{cs[0]["id"]}"></course-quiz>\n\n## Related chapters\n\n'+'\n'.join(f'- [{c["title"]}](../lectures/lecture-{c["id"]:02}.md)' for c in cs)+'\n'
 if lab=='process':text+='''\n## Process relationships

```mermaid
flowchart TD
  A[Change request] --> B[Impact analysis]
  B --> C{High impact?}
  C -->|Yes| D[Expanded review]
  C -->|No| E[Routine review]
  D --> F[Implementation]
  E --> F
  F --> G{Validation passes?}
  G -->|No| F
  G -->|Yes| H[Release and monitor]
```
'''
 (R/(lab+'.md')).write_text(text)
(R/'index.md').write_text('# Interactive laboratories\n\nTen reusable browser laboratories support prediction, computation, and controlled animation. No backend, registration, or paid service is required. Each includes assumptions, guided experiments, and a knowledge check.\n\n'+ '\n'.join(f'- [{v[0]}]({k}.md) — {v[1]}' for k,v in info.items()))
