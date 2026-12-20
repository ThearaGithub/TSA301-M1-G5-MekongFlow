# How to use the scaffold

This is Project Scaffold v9, a companion to Final Project Guide v9. The guide permits adapting and combining notebooks. The worked demonstrations are distributed separately and are not part of this repository. All marks, dates and rubric descriptors remain as in the guide.

## Learn, then implement
1. Use the separately distributed TSA301 Learning Materials package. Run the two worked examples and complete the guided SES exercise. Read the code and explain it to a teammate. These are not project deliverables and should not be substituted for your own work.
2. Complete the six notebooks in `notebooks/project/` using your own dataset, modelling choices and implementation. Each starts with imports and repository-path setup, followed by TODOs and reasoning prompts. The TODO cells intentionally do not calculate your results.
3. Use your own data preparation workflow consistently across notebooks. Save permitted intermediate files or implement reusable functions; if data cannot be shared, document authorized retrieval and keep the files out of Git. Document exact paths, schemas, run order and package versions in README.
4. Record your own model results, plots and limitations. A copied demonstration with only a changed filename is not sufficient evidence of understanding. Acknowledge external code, examples and AI assistance; verify and explain your implementation.

## Evidence by checkpoint
| Due date | Project notebooks | Other evidence |
|---|---|---|
| 17 Dec | Topic registration only | Preferred + alternative; two groups maximum per category; check duplicates |
| 21 Dec | 01 | Proposal, data documentation, roles and GitHub |
| 25 Dec | 02–04 | Chronological split, baseline, one additional taught model, preliminary validation and contribution log |
| 30 Dec | 05 | Comparable validation, frozen model decision, held-out evaluation, limitations and team progress |
| 4 Jan 2027 | 06 + all earlier notebooks | Final forecast, README, reproducibility, presentation and individual defence |

## Validation guardrails
Reserve final test dates before exploring target patterns. Use training data for learned preprocessing and model fitting; validation for comparison and selection. Freeze the selected method and evaluation protocol before checking test outcomes. In rolling evaluation actual observations may be used only after they become available; fixed multi-step forecasting cannot use actuals within its forecast horizon. Use matching origins, target timestamps, horizon steps, units and information for all comparisons. Report the test result without tuning on it.

## Submission
One repository per group, lecturer access, dated commit or tag per checkpoint, via the lecturer-announced channel. Do not upload the separate learning package or its practice outputs into your project repository. See `assessment_rubrics.md` for existing performance descriptors. Project notebooks may be combined or renamed if the run order is clear. Deployment is optional and ungraded.
