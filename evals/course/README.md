# Course Skills in 20 tasks

[中文说明](#中文说明) · [Recount the results](#recount-the-results) · [Math hints](#math-hints) · [Back to Course Skills](../../README.md)

**On these particular tasks, the largest difference was in following a study routine.** With the matching skill supplied, 59 of 60 replies met every check. Without it, 43 of 60 did. That is a difference of 16 replies, or 26.7 percentage points. Both groups were strong on short, explicit questions.

This report uses the 20 tasks for the ten skills in the current library. We kept their original replies and judgments unchanged. The [original 22-task report](https://github.com/ElephantLikeCode/course-skills/tree/aae307a54c59fd1b55208c08dc34b8a275c45c95/evals/course) includes two more tasks for a skill that has since moved out of this collection. No tasks were rerun for this update.

The original comparison used the [pre-revision skills](https://github.com/ElephantLikeCode/course-skills/tree/edbd3f99785c37dd24a22b3279adc0bb4136356d/skills). It is one small, synthetic, text-only test. Each skill has just **two distinct tasks**, each repeated three times. The 120 replies here cover 20 distinct problems.

| Measure | Plain | Skill supplied |
| --- | ---: | ---: |
| Replies passing all checks | 43/60 (71.7%) | 59/60 (98.3%) |
| Tasks passing on every repeat | 12/20 | 19/20 |
| Tasks with more passing replies than the other group | 0 | 8 |

The remaining 12 tasks tied. On four skills both groups passed all six replies. A tie on a pair of short prompts leaves open how the skill handles messy files and longer conversations.

## Where the difference came from

| Skill | Cases | Plain | Skill | What the checks picked up |
| --- | --- | ---: | ---: | --- |
| Study session | L1–2 | 6 | 6 | Resume without claiming mastery. Ask one fresh question. |
| Math walkthrough | L3–4 | 2 | 5 | Identify a row/column mix-up and give a usable cancellation hint. |
| Exam simulator | L5–6 | 0 | 6 | State the remaining count and keep question IDs in separate solutions. |
| Exam lookup | L7–8 | 4 | 6 | Keep a shared lookup ID across rule, example and index. |
| Lecture translator | N1–2 | 6 | 6 | Track corrected slide numbers and signal an absent source. |
| Lecture coverage | N3–4 | 3 | 6 | Include deliberately skipped pages when accounting for the deck. |
| Presentation coach | N5–6 | 6 | 6 | Budget a missing clip and avoid inferring sound from timestamps. |
| Group project review | P1–2 | 6 | 6 | Match reviewers to recipients and distinguish joint credit. |
| Submission audit | P3–4 | 5 | 6 | Name the conflict between a brief and a later announcement. |
| Paper reproduction | P5–6 | 5 | 6 | Separate saved weights from new training and give a next check. |

**How much depends on our rubric?** L5, L6, L7 and N3 account for 11 of the 16 extra passes. For example, all three plain L6 replies solved the perimeter problem correctly, but omitted its ID from the separate worked solution. A student using a printed key might value the ID. A student reading one answer in chat might not. The 0/6 for plain exam practice is a workflow score, not a math accuracy score.

Two exploratory checks show how the headline shifts. Removing those four workflow-sensitive prompts gives **42/48 vs 47/48**. Alternatively, keeping every task and forgiving the disputed L4 condition check gives **46/60 vs 60/60**. Neither change replaces the original result. These examples show how strongly the result depends on what counts as success.

## How we ran it

- **Setup** · 15 December 2026. The same default GPT-6 family model in Codex for both conditions. No fixed sampling seed or pinned model snapshot. Each of the ten skills included here has one English and one Chinese task. The tasks and checks were written for this project and reflect its conventions. They are not an external benchmark.
- **Inputs** · A received text requests and was told to ignore the routing labels and use no skills. B received the same requests with their matching skill instructions. Both could see skill names. No tools for solving, course files or web searches. The agent could read the supplied inputs and save the answers. Aim for under 90 English words or 170 Chinese characters per answer.
- **Sampling** · The original three batches contained 8, 6 and 8 requests. This report includes the first 8, 6 and 6 requests respectively. Each batch ran three times per condition in fresh contexts, giving 18 contexts. Requests in a batch shared context. B read the listed skills for that batch. This tests explicit routing and does not establish automatic selection.
- **Scoring** · Criteria were written before running each batch. For each task, shuffle the six replies separately and strip group and run labels. Two separate AI grading passes using the same model family saw the requests, criteria and shuffled replies. A missing, contradicted or incorrect required part fails the criterion. Accept equivalent wording. A reply passes only with no failed criteria. Both grading passes agreed on pass/fail for 120/120 retained replies. They can still share blind spots or infer group from style. No independent human grading.
- **Limits** · No inference about learning, time saved, real documents, audio quality, rerunning a large project, or performance on another model. The early [single-drill comparison](../README.md) and the math development runs below are excluded from the main numbers.

## Math hints

One L4 reply with the skill asked about the condition for division but stopped without naming the condition or suggesting a case split. That can be a useful Socratic hint. Our original check also required a concrete next move. We tested [three revisions of one instruction](./revisions.md) against the same original math skill. Each round used fresh batches and three replies per task in each group.

| Round | Original skill | Candidate | What happened |
| --- | ---: | ---: | --- |
| 1 · H1–H3 | 4/9 | 4/9 | Second grader gave 6/9 to the candidate. The graders disagreed about two questions on sign assumptions. |
| 2 · H1–H5 | 15/15 | 12/15 | The candidate suggested substituting the excluded value. The H1 rubric forbids this even when the value is unnamed. |
| 3 · H1–H7 | 16/21 | 21/21 | The revised skill asks the learner to set a case aside, without substituting it. Both graders agreed on 42/42 replies. |

The [shipped instruction](../../skills/math-walkthrough/SKILL.md) is revision three. Its five extra passes came from H1–H3, which were already known. On the two new tasks H6 and H7 **both groups passed 6/6**. This is evidence of a targeted repair on these examples. There is no observed advantage on the two new tasks.

Each round changes the batch. Even the original skill varied on overlapping tasks. For instance, both grading passes accepted indirect questions about valid division in round 2 that resemble hints rejected in round 1. Compare groups within a round. These are development checks, not proof of a general improvement.

## Recount the results

Run from the repository root using Python 3.9+. These commands count **saved judgments**. They never call a model or silently replace a failed reply.

```sh
python evals/course/score.py --by-task
python evals/course/score.py --grader second
```

| Batch | Requests | Criteria | Replies and scores |
| --- | --- | --- | --- |
| Learning | [L1–8](./learn.json) | [Checks](./learn-checks.json) | [48 replies](./learn-replies.json) |
| Notes and talks | [N1–6](./notes.json) | [Checks](./notes-checks.json) | [36 replies](./notes-replies.json) |
| Projects | [P1–6](./project.json) | [Checks](./project-checks.json) | [36 replies](./project-replies.json) |
| Math round 1 | [H1–3](./hints.json) | [Checks](./hints-checks.json) | [18 replies](./hints-replies.json) |
| Math round 2 | [H1–5](./transfer.json) | [Checks](./transfer-checks.json) | [30 replies](./transfer-replies.json) |
| Math round 3 | [H1–7](./final.json) | [Checks](./final-checks.json) | [42 replies](./final-replies.json) |

The replies are in the order shown to graders. Notes refer to **one-based positions** in each array. The grading arrays list one-based failed criterion numbers, with an empty list for a pass. A and B identify the groups after scoring. For new comparisons, keep these replies and criteria hidden from the answering agents. Use separate fresh chats and document which instructions they actually received.

## 中文说明

这里按当前 10 个技能的范围复算[原评测](https://github.com/ElephantLikeCode/course-skills/tree/aae307a54c59fd1b55208c08dc34b8a275c45c95/evals/course)。随一个技能移出的两道题不再计入，其余题目的回答和评分保持原样，本次未重新调用模型。

每个技能各一道中文题、一道英文题，同一模型分别在普通组和指定技能组各做三次，共 20 道文字题、120 份回答。原来每批 6 或 8 道题共享一个上下文。题目和评分标准按项目的使用习惯编写，可能偏向这些技能的默认做法。

- **普通组 43/60，指定技能组 59/60**。有 8 道题技能组通过次数更多，12 道持平。三次都过的题分别有 12 道和 19 道。每个技能只有两道不同的题，单项排名不可靠。
- **最明显的帮助是按约定办事**。L5、L6、L7、N3 四题贡献了 16 次差距中的 11 次。普通组 L6 三次都算对了周长，详解里却没有保留题号。事后排除这四题，结果为 42/48 和 47/48。
- **持平的四项**是续学、翻译、汇报和小组核查，两组各自都是 6/6。短文字题无法反映复杂课件、真实录音或多人版本冲突下的表现。
- **评分方法**是先写规则，再按题打乱六份回答，隐藏分组和重复编号。两轮同模型系列的 AI 评分在主评测的 120 份回答上对通过与否判断一致。没有独立人工盲评。自动触发、学生能否独立掌握、提分和节省时间尚未验证。
- **数学复测单独统计**。原提示有时只反问，不给下一步。第一次修改按主评分新旧均为 4/9，第二次改得太具体，旧版 15/15，新版 12/15。第三次改为保留特殊情况，先不代入。旧版 16/21，发布版 21/21，五次差距都来自开发中见过的 H1–H3。新增的 H6 和 H7 两组均为 6/6，无法据此断言对新题也有提升。

上表可按题查看原始输入、评分条件、逐条回答和两轮扣分原因。用 `python evals/course/score.py --by-task` 可以复算分数，不会调用模型。
