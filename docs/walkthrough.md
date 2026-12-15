# Four things to try

[English overview](../README.md) · [中文说明](../README.zh-CN.md) · [Six more practice cases](./practice-cases.md)

All examples are synthetic. Open the repository root in an agent that can read local files. Use each named skill if installed, or give the agent the path to its `SKILL.md`. For a quick test without a model, run `python demo.py` or `python demo.py --lang zh`. The script checks the fixtures in exercises 3 and 4, including the presentation timing in the submission. The teaching and indexing examples need an agent.

从仓库根目录开始，以下每个示例任选一种语言。若没有安装技能，先让能读文件的 AI 打开对应的 `SKILL.md`。也可以下载[单文件试用页](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/Course-Skills.html)，从里面选择相同的练习。

## 1. Return to one question · 接着上次学

[Study Session](../skills/study-session/SKILL.md) · [Mini lecture](../examples/lecture.md) · [Checkpoint](../examples/checkpoint.md)

```text
Use $study-session with examples/lecture.md and examples/checkpoint.md.
Answer my open question only. Keep the English terms in the Chinese explanation.
Finish with a checkpoint for my next chat.
```

> 请用 $study-session 读取 examples/lecture.md 和 examples/checkpoint.md。只讲上次没懂的那一点，中文解释，保留英文术语。最后写下两行进度。

核对要点是只讲到 §2。十次观测等权，合并均值为 74。看懂示范和独立做对要分开记录。

**Check the behavior.** The lesson should stop at §2. Each observation gets equal weight, so the group sizes matter. The overall mean is 74. Seeing the explanation should leave independent practice unassessed. If you ask for a quiz instead, the first turn should give a question without an answer key or a sample answer that gives the solution away.

## 2. Turn the question into something easy to find · 做速查表

[Exam Lookup](../skills/exam-lookup/SKILL.md)

```text
Use $exam-lookup with examples/lecture.md and examples/checkpoint.md.
Make a bilingual quick reference and one worked example for the open question.
Use stable section IDs. I am studying at home and have no fixed print layout.
```

> 用 $exam-lookup 读 examples/lecture.md 和 examples/checkpoint.md。针对我没懂的地方整理平时用的中英速查表、一道分步例题和一个检索入口。现在还没排版。

核对“合并两组平均数”和“加权平均数”是否都能找到同一编号的规则与例题。讲义章节和新文档页码需要分开。

**Check the behavior.** Try to find the calculation using either “combine group averages” or “加权平均数”. The short rule and the worked example should share a stable ID. The original §2 is a source, not a page number in a document that has yet to be printed.

## 3. Check two handouts together · 核对多份讲义

[Lecture Coverage](../skills/lecture-coverage/SKILL.md) · [Example ledger](../examples/review.json)

```text
Use $lecture-coverage on examples/review.json.
Where should I resume? Distinguish missing records from unanswered questions.
```

> 请用 $lecture-coverage 看 examples/review.json。区分漏记、主动跳过、覆盖待核实和已收录但我还有疑问的页面。

共 11 页，8 页有记录，1 页主动跳过。Lecture A 第 5 页漏记，第 8 页待核实。第 3 页已经收录，学生仍然想知道为什么较大的组权重更高。这条疑问单独保留，页数仍为 11。

The ledger is a separate exercise. It covers 11 source pages. Eight have destinations, one is intentionally skipped, Lecture A page 5 has no recorded destination, and page 8 needs a notation check. Page 3 is mapped, yet the learner still has a question about group size. The question is tracked separately and does not add a page. Without the actual notes you cannot tell if page 5 was omitted or just left out of the ledger.

```sh
python skills/lecture-coverage/scripts/pages.py check examples/review.json
```

## 4. Check the final submission and rehearsal

**核对提交包和排练时间**

[Submission Audit](../skills/audit-submission/SKILL.md) · [Presentation Coach](../skills/presentation-coach/SKILL.md) · [Brief](../examples/brief.md) · [Final ZIP](../examples/submission.zip)

```text
Use $audit-submission and $presentation-coach to review examples/submission.zip
against examples/brief.md. Check the timing in the archive. Keep the opening
and handoff. What needs to change? Leave all files intact.
```

> 用 $audit-submission 和 $presentation-coach 对照 examples/brief.md 检查 examples/submission.zip。开头和交接保留，哪里还要调整？只核查，不改文件。

README 应在根目录，实际放在 docs 下。已选片段共 47.5 秒，缺少限制条件这一段。给结果和限制条件合计留 27.5 秒，最后再核对报告中的结论。

| Requirement | Evidence in the ZIP | What to do |
| --- | --- | --- |
| Three nonempty root files | `report.md` and `rehearsal.json` are at the root. The README is under `docs/`. | Move the README to the root. |
| All four parts | The report claims a complete plan, but no selected clip is assigned to `5.limit`. | Listen to the takes and choose a clip for the limitation. |
| At most 45 seconds | The three chosen intervals total 10 + 30 + 7.5 = 47.5 seconds. | Keep the opening and handoff. Allow at most 27.5 seconds for result and limitation together. |
| Accurate report | The report says the edit fits. | Recheck the final plan, then update the report and rebuild the ZIP. |

```sh
python skills/audit-submission/scripts/inventory.py examples/submission.zip --require README.md --require report.md --require rehearsal.json
python skills/presentation-coach/scripts/timing.py examples/rehearsal.json
```

The standalone [edit plan](../examples/rehearsal.json) is a copy of the one in the ZIP. `demo.py` reads the archived plan. These two individual commands and the ledger check above each exit with code 1 to signal findings. The combined demo prints the findings and exits successfully. Use the recording to verify what was actually said.

## One course, two chats

**在两个对话里分别讲课和刷题。** Use a private scratch folder containing copies of [the lecture](../examples/lecture.md) and [the practice bank](../examples/practice.md). Open that folder with a file-aware agent. Use one language per turn. If you already keep a progress note, name it in the request.

先把[讲义](../examples/lecture.md)和[题库](../examples/practice.md)复制到同一个练习目录。让 AI 打开这个目录。下面每一步任选一种语言。已经有进度文件时，直接告诉 AI 文件名即可。

**1 · Lesson / 讲课**

> Use $study-session. I've seen the demonstration through §2 of lecture.md. Before we go on, why does group size matter? Save my place in this folder. Later I want to check if my sheet explains the difference between choosing a group and choosing an observation. Leave the sheet alone for now.

> 用 $study-session。lecture.md 的 §2 我看过演示了，回头问一句，组里有多少人为什么会有影响？先把进度存到这门课目录。选一组和选一个观测值的区别先记着，学完再查提纲，先别改。

**2 · New chat, same course / 另开对话练题**

> Use $exam-simulator with practice.md. I finished A2 on paper and haven't checked it. Save my practice progress in this course folder. Keep the original questions and give me just one at a time when I return.

> 用 $exam-simulator 看 practice.md。A2 我在纸上做完了，还没核对。把刷题进度也存在本课目录。下次保留英文原题，一次一道。

**3 · Reopen the folder / 换个对话接着学**

| Ask / 你可以说 | Check / 应该看到 |
| --- | --- |
| `$study-session` Continue the lesson. / 接着讲课。 | §3 on changing the sampling rule. Watching §2 alone leaves independent work untested. / 接着讲 §3，§2 只看过演示。 |
| `$exam-simulator` Resume my drill. / 接着刷题。 | S1 alone, no answer. A2 remains unchecked. / 只出 S1。A2 仍是未核对。 |
| `$exam-lookup` Did that point make it into my sheet? / 之前的问题写进提纲了吗？ | No sheet was supplied, so coverage is unverified. With a sheet, look for a precise location or the missing distinction. / 这里只有待核对记录，没提供提纲时不能断言已写。 |

The shared note is optional. Save in one chat before resuming in another. The page only copies instructions. In a text-only chat, paste the handoff and attach any referenced material again. Keep personal notes out of public repositories.

进度文件按需保存。等一个窗口保存完，再到另一个窗口读取。网页只负责复制指令。普通对话可以粘贴进度，并补上需要的材料。个人记录请留在私有目录。
