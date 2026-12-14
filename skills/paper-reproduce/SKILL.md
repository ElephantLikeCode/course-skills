---
name: paper-reproduce
description: Check whether a supplied paper or project report can be reproduced from its existing code, data and final deliverable. Use for 复现实验、重新训练核验、精简包可复现性 or reconciling a reported number with a rerun. For comparing two ready-made prediction files alone use compare-eval-runs.
---

# Paper Reproduction Check

Answer a concrete claim about a particular package. Keep each result tied to the evidence that produced it. This skill is for supplied implementations. If all you have is a paper, identify what is missing and offer a verification plan. Do not silently substitute a new implementation.

## Pin down the claim

- Locate the claim in the exact report version, including footnotes. Record the metric definition, numerator and denominator where relevant, dataset revision, split, preprocessing, model variant, seed policy and rounding. Mark any material unknowns.
- Resolve the target first. A reduced submission, the latest working tree and the repository snapshot can differ. Compare the final report, entry point, configs and required assets with the intended reference using content digests or direct diffs when possible. Same filenames and recent timestamps are insufficient. Expose omissions even if a neighboring checkout could supply them.
- Select the shortest path that answers the actual question. If asked only for an inspection, stop there. A request to verify fresh training needs the fitting stage. Do not substitute inference with existing weights.

## Keep the evidence levels separate

| What you actually did | What you may conclude |
| --- | --- |
| Inventory and inspect | The named inputs and instructions are present or missing. Execution remains untested. |
| Read logs or rescore saved outputs | An archived outcome or its arithmetic is supported. Identify the exact split and version. |
| Execute evaluation with supplied weights | The evaluation ran with those weights. Training remains unverified. |
| Fit from the declared initial state and evaluate | Report the observed result under those settings. One rerun cannot establish stability across seeds. |

## Run only what is needed

When a run is in scope, inspect the entry point before execution. Work from an isolated copy of the selected package, keep original outputs intact and write fresh outputs separately. Check for silent reuse of checkpoints, cached predictions, implicit downloads, parent-directory imports and hard-coded local paths. Respect resource and authorization limits. If blocked, report the stage, missing requirement and the evidence still available.

Follow the documented environment, command, paths and options. Record what actually ran, including important deviations. Distinguish required initialization weights from a previous trained checkpoint. Verify that the run actually entered fitting and produced new results before calling it retraining. If an input is missing, write down the failed check before attempting a separately authorized repair. A successful repair does not make the original package complete.

## Resolve the result

Compare like with like. Keep units and rounding explicit. If a number differs, first check that the reported and fresh runs used the same split, denominator, metric and configuration. Test one source of discrepancy at a time. Do not select a convenient seed, change a tolerance or borrow a cached result to manufacture agreement.

For a small classification run, verify the counts from individual predictions and trace a mismatch where possible. Check the unit used to separate train and test observations. Repeated feature values can have different labels. Without stable sample IDs or a split rule, avoid inferring duplicate records from feature overlap alone. Separate reproducibility of the metric from validity of the evaluation.

Lead with the strongest verified claim and its limits. Give a compact record with report location, package version, command, observed versus claimed value and remaining uncertainty. Distinguish a contradicted number from an untested one. If the goal is to trim a package, repeat the clean check on the exact rebuilt candidate before reporting success.
