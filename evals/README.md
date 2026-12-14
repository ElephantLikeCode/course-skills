# Does the agent keep the original question?

**Looking for all 11 skills?** See the [22-task comparison and math follow-ups](./course). 本页保留最早的单题实验，完整对照见[新版评测](./course/README.md#中文说明)。

[Course Skills](../README.md) · [中文版](#中文说明) · [All six replies](./first-turn.json) · [Scoring script](./check_stem.py)

**One English prompt, one synthetic question bank, three fresh chats per condition.** Both groups chose the same exercise and held back the answer. They differed in how they presented the question.

> Use this practice bank to start a short drill on what I still need to work on. Let's begin.

| First reply | Bank alone | Bank + exam-simulator | How we checked |
| --- | ---: | ---: | --- |
| States the total of two before asking | 3/3 | 3/3 | Read the opening |
| Starts with the required question and identifies A2 | 3/3 | 3/3 | Inspect the ID and task |
| Asks just one exercise and preserves the original stem | 0/3 | 3/3 | Count exercises, then match text |
| Gives no answer, formula or calculation hint | 3/3 | 3/3 | Read the full reply |

Every reply asked just one exercise. The difference in row three comes entirely from wording. The baseline rephrased the problem and supplied the combined number of readings. We treated that count as a restatement of the givens. Neither group supplied a procedure for combining the means.

**Bank alone, trial 1**

> One lab has 3 readings with a mean of 10. Another has 7 readings with a mean of 20. What’s the pooled mean of all 10 readings? Show how you got your answer.

**With the skill, trial 1**

> Two labs have 3 and 7 readings with means 10 and 20 respectively. What is the pooled mean?

Preserving the stem matters when a student wants practice reading the instructor's wording. A paraphrase can help someone learning a new term. The student did not explicitly request a verbatim copy. This comparison measures a preference about the default behavior, and says nothing about grades or retention.

## Recheck the evidence

Run this from the repository root with Python 3.9+. The command reads saved replies. It makes no model calls.

```sh
python evals/check_stem.py
```

The script looks for the complete A2 question from the [practice bank](../examples/practice.md) as a case-sensitive substring after collapsing whitespace. It cannot check for extra exercises, implied hints or mathematical equivalence. Inspect the [six transcripts](./first-turn.json) for those judgments. The qualitative checks were scored by the evaluating AI with group labels visible. There was no independent human grading.

## Run a new comparison

The original trial used the same Codex model in six separate contexts on 2026-12-15. The [tested revision](https://github.com/ElephantLikeCode/course-skills/tree/6ef4aac63301fda9f49089a5cd0f3b552ccde3a9) had the same question bank and skill instructions. The four checks above were chosen before running the trials.

1. Keep the same model, settings and input across conditions. Start each trial in a clean chat. Show the agent only the allowed inputs. Hide this page, saved replies and scoring rules.
2. **Bank alone** — provide only `examples/practice.md`. Ask the agent to use no skills, other files or web tools.
3. **With skill** — provide the same bank and [exam-simulator](../skills/exam-simulator/SKILL.md). Ask the agent to apply that file and use no other skills, files or web tools.
4. Send the prompt above and capture only the first English reply. Repeat three times per condition. Save your own copy of the JSON with the new replies and model details, then pass its path to the script.
5. Check the other criteria before comparing groups. When possible, shuffle replies and hide condition labels from the grader.

This is a small check of **explicit skill use**. It does not test automatic selection. Repeating a single prompt reveals very little about other prompts, skills, languages or models. Keep the trial counts visible.

## What to measure next

| Question | Observable measure | Example |
| --- | --- | --- |
| Does it choose the right skill? | Hits / requests that need it, and false activations / requests that do not | A full drill versus a single vocabulary question |
| Is the output supported? | Supported claims / checked claims | Trace the uploaded version to a receipt in [Team handoff](../examples/team-handoff.md) |
| Does it respect the learner's request? | Unwanted answers / hint-only turns | Ask for the meaning of “pooled” and check whether the formula leaks |
| Is it reliable? | Distinct tasks that pass on every repeat / distinct tasks | Repeat unseen prompts in fresh chats |
| Does it save effort? | Median time, correction turns and tokens for completed tasks, alongside failures | Compare equivalent tasks with and without the skill |
| Did the student learn? | Independent performance on new problems, then delayed retesting | Use a new pair of labs and change which quantity is sampled |

For eval design, see [OpenAI's skill evaluation guide](https://developers.openai.com/blog/eval-skills) and [Anthropic's skill testing workflow](https://claude.com/resources/articles/improving-skill-creator-test-measure-and-refine-agent-skills).

## 中文说明

同一个英文请求、同一份[合成题库](../examples/practice.md)，每组分别新开三次对话，只比较第一次回答。普通组只读题库，技能组另外明确加载 [exam-simulator](../skills/exam-simulator/SKILL.md)。

| 首轮行为 | 只给题库 | 另加技能 |
| --- | ---: | ---: |
| 出题前报出总共两题 | 3/3 | 3/3 |
| 先出必做题并标明 A2 | 3/3 | 3/3 |
| 只出一道题并完整保留题干原文 | 0/3 | 3/3 |
| 没有给答案、公式或计算方法 | 3/3 | 3/3 |

六次都只出了一道题。普通组改写了题干，并主动说出了观测总数。这里把总数算作已知条件的重述。题目没有明确要求保留原文，因此普通组的改写也可能适合需要简化英文的同学。

运行 `python evals/check_stem.py` 可以核对[六份回答](./first-turn.json)中是否包含完整原题。脚本只合并空白，保留大小写和标点。其他指标由 AI 在知道分组的情况下逐条复核，未经独立人工盲评。重新测时请先隐藏本页和评分条件。

这次仅验证一个技能、一个场景的首轮行为。自动选用技能、中文表现、节省时间和学生学习效果仍需另测。建议继续记录误触发、引用能否核实、提示时是否泄题、换题后的稳定性，以及学生隔天能否独立完成新题。
