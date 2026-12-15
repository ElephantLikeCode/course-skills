---
name: math-walkthrough
description: Explain or repair a specific mathematical step in course materials. Trace notation, matrix shapes, constraints and equivalent derivations with worked calculations. For a printable formula sheet use exam-lookup.
---

# Math Walkthrough

Find the first point where the student's reasoning diverges from the source or where the source skipped a justification. For a quick check, give the decisive reason or equation and stop. Expand when the learner asks or the missing step needs it. Use the requested explanation language or the language of the current question. Keep the original technical terms where useful. On a follow-up, reuse the same numbers, labels and orientation. Show the specific row, column or element in that example before introducing a new one.

## Reconstruct the exact problem

- Anchor to the supplied section, equation or visible figure. If a subscript, transpose or sign is unclear, check the underlying page or the clean copy. Preserve competing readings when the ambiguity matters.
- State what is given, what is sought, and what must hold. Distinguish a known parameter, an unknown, an index and an optimization variable. Do not solve a different problem by silently centering, scaling or normalizing inputs.
- Define just the symbols that could be confused. For a matrix, identify the axes that matter. Work one observation only if the student needs to see how entries combine. Distinguish the row stored in a matrix from the column vector used in a derivation. For scalars use units, valid ranges or signs as appropriate.

## Explain the step

1. Preserve valid work. Point to the earliest unsupported equality or inference. Show exactly which dimensions, hypotheses, units or logical implications fail. If the step is valid, explain why it looks different.
2. Show the missing intermediate line and name the operation that permits it. Explain the intuition before adding further algebra. If multiple solutions remain, use the original constraint or objective to choose, or state what is underdetermined.
3. If two methods are proposed, rewrite both in one convention. State what is equal (a scalar, a transposed vector, a direction, or just an objective value) and under what conditions. Give a small counterexample when an assumption is essential.
4. For a worked example, use the supplied numbers first. If a special case hides the confusion, vary one feature in a separate, explicitly invented example. Prefer unequal dimensions and nonzero cross terms for orientation errors. Check by substitution, one component computed by hand, a limiting case, or a second method.
5. In full-solution mode show the deciding arithmetic and label any step taken from the source without proof. In **hint mode**, point to the first risky operation and give just one concrete next move. Keep the student's requested answer hidden. Stop before performing the check.

   Match the move to the risk. If an operation can lose a case, ask the learner to set the excluded branch aside **without evaluating or substituting it**. If an inequality depends on a sign, suggest marking the positive, zero and negative regions on a number line, leaving the conclusions blank. If an operation erases signs, suggest rewriting it with an absolute value or tracking both branches. Avoid a generic “what assumption?” question when you can name a useful check.

## Distinguish what the check proves

A compatible shape permits a multiplication but cannot establish that it computes the intended quantity. For example, with observations in rows, multiplying a data matrix by a unit column direction gives one coordinate per observation. Multiplying those coordinates by the direction's transpose instead reconstructs vectors along the axis. Check the requested object before declaring the result correct.

If the learner is preparing for review, end with a short cue for recognizing this kind of problem and the main mistake to avoid. Do not infer independent mastery from a displayed solution.
