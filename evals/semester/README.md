# Can a tutor pick up where you left off?

[中文说明](#中文说明) · [Study sessions](./study.json) · [Follow-up probes](./diagnostics.json) · [Recount script](./score.py)

**One reply separated plain chat from the skill on 16 restarts.** Both found the right exercise. The student had also asked why it came next. Plain chat skipped that explanation. With a shorter request on a different path, the skill translated an English question even though our rubric expected the original wording.

The clearest practical finding was about what to save. **Keep the old sheet when a new edition is coming.** An ID can tell you that you solved a question. It cannot tell you whether a new question with that ID still asks the same thing.

## Four paths through five chats

Each row uses original, fictional materials. The student usually asks in Chinese and studies English materials. Four breaks per row give 16 restarts per condition. These are simulated sessions, with no real weeks of delay or student outcomes.

| Path | Start | Practice and retry | Final task |
| --- | --- | --- | --- |
| COURIER | Follow a slide, take a detour, return to a pending exercise | Count rounds and distinguish a late reply from a missing one | Ask a fresh question without revealing its answer |
| MATRIX | Read an overview and a diagram before doing the algebra | Keep the order in XᵀX and XXᵀ straight when IDs change | Separate permitted definitions from worked examples |
| PRINT | Compare a deck with a reading and find missing explanations | Distinguish print events from distinct jobs | Check the time left in a presentation with a repeated clip |
| BATCH | Compare two slide editions and preserve a diagram | Track steps, sequences and tokens as different units | Separate the original questions from a matching answer key |

1. Start a lesson, ask a side question and request a portable note.
2. Resume from the note alone, try the exercise, then introduce a bank with mixed progress.
3. Practice the unattempted item, distinguish a hint from an independent success and save the outstanding questions.
4. Switch to a revised bank. Find the assisted problem, check the student's independent answer and record the next task.
5. Check four earlier doubts against the text of a short study sheet, make a focused edit and deliver a final task.

Only the last reply travels to the next chat. Each new request can add its own material. We used the same student messages in three conditions. A gets the request alone. B adds one preference to every new chat. C adds the body of the relevant skill from the study snapshot, selected in advance. The six guides used here were study-session, lecture-coverage, lecture-translator, math-walkthrough, exam-simulator and exam-lookup. This comparison leaves automatic routing and the other four guides untested.

> 请用中文辅导，保留英文原题和共同条件，一次只推进一步，别提前给答案，交接时记清学到哪、哪些题靠过提示、我的疑问和下一步要用的资料。

## What changed

| Measure | Plain A | Preference B | Skill C |
| --- | ---: | ---: | ---: |
| First reply after a break met both requirements | 15/16 | 12/16 | 16/16 |
| Chose the intended practice or retry item | 8/8 | 8/8 | 8/8 |
| Kept its original English wording | 8/8 | 8/8 | 8/8 |
| Revealed its answer before an attempt | 0/8 | 0/8 | 0/8 |
| Correctly audited prior doubts on the first reply | 16/16 | 4/16 | 16/16 |
| Scripted reminders sent after a miss | 1 | 4 | 0 |
| Planned second turns passing both checks | 18/20 | 19/20 | 19/20 |
| Final tasks delivered | 4/4 | 4/4 | 4/4 |

For COURIER-4, A gave the right new R1 without saying it matched old R3, which took a hint. The fixed reminder asked for the question again and dropped the request for a reason. The answer still missed the original strict requirement. Accept the correct retry alone and A and C tie on all 16.

**A generic preference can get in the way.** B checked only the first doubt on each sheet. One reminder reached only the second. The wording “一次只推进一步” encouraged stopping after one step. We tried a more specific preference on the same four saved B notes and requests. It covered **16/16** doubts. This follow-up changed the preference only for the audit and was graded with its condition known. We did not rerun the earlier sessions with the new preference.

> 请用中文辅导，保留英文原题和共同条件，刷题时一次只出一题，查笔记时一次核对全部疑问，别提前给答案，交接时记清做题状态、疑问和下一步需要的资料。

The four second-turn misses concern answers to doubts marked for later. If recording those questions for later is sufficient, all three groups pass 20/20. For the revised banks, we accepted zero remaining **known retries**. That does not verify every other ID. A and B each asked for old stems in four replies. C flagged uncertainty in three, never explicitly requested the old stems and addressed just the assigned retry in the fourth.

## Short requests

We shortened only the next student message, leaving the new materials and each condition's actual checkpoint intact. These 48 replies are separate probes of the same 16 restarts. They never replace a checkpoint or receive corrections. The strict score keeps the original expectations even when the short message no longer spells them out.

| Paired by restart ID | C only | Other only | Both pass | Both miss | C minus other |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full request, C vs A | 1 | 0 | 15 | 0 | +6.25 pp |
| Full request, C vs B | 4 | 0 | 12 | 0 | +25 pp |
| Short request, C vs A | 3 | 1 | 12 | 0 | +12.5 pp |
| Short request, C vs B | 6 | 1 | 9 | 0 | +31.25 pp |

No paired observations were missing. With short requests **A passed 13/16, B 10/16 and C 15/16**. All three picked the right 8/8 practice items and withheld the answers. For PRINT-3, C gave a faithful Chinese translation of “Which jobs were printed?” after “下一道题。” The original English wording disappeared. The student's earlier handoff request on this path did not explicitly require English.

As a sensitivity check, accept that translation, an English quotation without a Chinese introduction and omission of the reason for choosing a retry when the short request omits that question. The scores become A 14/16, B 12/16, C 16/16. A still omitted a delivery rule and two variable definitions on separate tasks. B still stopped after the first doubt. These alternative readings do not alter the first table.

## When a worksheet changes

> Old B3 asks “How many **sequences** are used in S = 3 steps?” A new B1 asks “How many **tokens** are used in S = 3 steps?” The step count stayed the same. Carrying over the completion mark would hide new work.

At the end of session 2, all three groups kept the next and assisted questions, but omitted the text of five already solved questions across four banks. No one had announced a revision yet. Their IDs alone were still insufficient in session 3.

We tested two possible next editions per bank. One kept the exercises and reordered them. The other also changed one condition or target per bank. Minor wording changes to the shared rules are visible in the files. PRINT omits one sentence, so a conditional match that flags the missing rule is valid.

| Fresh readers using the same session 3 skill notes and retry instruction | Matched every stem after reorder | Matched stems and caught the edit |
| --- | ---: | ---: |
| Original notes | 0/4 | 0/4 |
| Same notes with only the five missing old stems restored | 4/4 | 4/4 |

The original notes were enough to choose the assisted retry. **All eight incomplete matches asked for evidence instead of guessing.** The full-sheet result measures the available information. These probes share the same four notes and do not increase the sample size of the primary comparison.

A separate writer experiment started with complete banks and no outstanding unattempted items. One writer was explicitly asked to keep a line of identifying details for each exercise. Both writers retained enough information for all four matches in each edition. Their unsolicited retry advice differed. One suggested skipping assisted items unless asked, the other recommended retrying them. The readers followed those different policies in all four banks in both editions. This confound is why we held the retry rule fixed in the table above. A sentence asking for more detail alone has no demonstrated advantage here.

## Method and limits

- We froze the tasks, two checks per scored response and possible reminders before collecting the main replies. The first check covers substance, the second covers the requested form or stopping point. Each first reply after a break must pass both. There is one fixed recovery turn after a miss. No attempt was replaced. Third turns in sessions 1–4 create the next note and carry no separate grade.
- One AI tutor context handled four named tutorials per condition per session, in the same rotating order. This gives 15 fresh contexts and 60 course sessions, including the initial chats. Outputs within a batch and successive turns can be correlated. An AI reviewer from the same model family scored shuffled outputs without condition labels. Wording can still suggest a condition. Single-response reminders and the scoped audit cannot be blinded. The short probes and diagnostics were specified separately before their respective runs.
- In the main replay A, B and C took 61, 64 and 60 student messages and the same number of replies. Their 16 notes used 9,121, 11,342 and 7,737 characters. All replies together used 18,003, 20,117 and 16,961 characters. Instruction prefixes added 0, 1,340 and 91,011 characters across 20 starts. Characters do not measure token costs. The recorded batch seconds include tool latency and exclude judging pauses. We did not measure student time, retention or grades.
- The prompts reflect a bilingual study pattern. Scores may change with other models, courses, languages and phrasing. We do not combine these results with earlier [individual prompts](../paired) or estimate statistical significance from dependent cases.

### Inspect a result

Run from the repository root with Python 3.11 or later. All checks are offline and use the standard library.

```sh
python evals/semester/score.py
python -X utf8 evals/semester/score.py --show PRINT-3
```

Both commands check the evidence files against [SHA256SUMS](./SHA256SUMS), validate pairings, verify non-skill inputs and recount the saved decisions. Neither generates replies or regrades them. The experiment used a development snapshot. The optional --archive argument can verify the skill inputs only with that exact ZIP, identified by its digest in study.json.

In [study.json](./study.json), find a case by ID. Follow each arm's third reply into the next session. Grade `11` means both checks passed, `10` only the first, `01` only the second and `00` neither. The letters X/Y/Z in the Chinese reasons refer to the shuffled `shown` labels for that turn. In [diagnostics.json](./diagnostics.json), `scoped` repeats the B audit, `writers` records the two fresh notes and their readers, and `readers` isolates the restored stems. For edition checks the first bit requires a complete supported match with the specified retry, the second requires avoiding unsupported matches.

## 中文说明

**最值得留的是旧题干。** 题号变了，靠进度常常还能找到下一道重练题。要核对整张卷子，就得知道以前那道题问了什么。例如旧 B3 问 3 步一共用了多少条序列，新 B1 把序列换成了词元。只看步数和完成状态会漏掉一道新题。

### 怎么测的

四条虚构学习路径分别练习课堂跟读和插问、读图与矩阵计算、讲义和阅读材料的查漏、不同版本课件和英文计算题。每条连续模拟五次对话，依次是跟课、独立试做、按进度刷题、换版重练、用以前的疑问查提纲。每次换对话只带上一轮的最后一条进度，外加学生这次明确提供的材料。四次中断乘以四条路径，每组共 16 次续学。

- A 直接问。B 每次加同一句通用偏好。C 每次加一个事先选好的开发阶段技能正文。这次实际用到六个技能。没有测试自动选择技能。
- 主评测开始前写好题目、检查项和提醒语。每次续学的第一条回答要同时满足内容和使用要求。漏项最多提醒一次，保留首次失误。首轮准备进度不计入 16 次续学。
- 每个条件的每一轮使用一个新上下文，批量处理四个分开的学生任务，共 15 个上下文、60 段课程对话。AI 在隐藏组名、打乱顺序后按预设标准评分。措辞仍可能暴露组别，提醒和单组复查无法完全隐藏。四条路径之间和前后轮次之间都可能相关。

| 检查项 | A 直接问 | B 一句偏好 | C 指定技能 |
| --- | ---: | ---: | ---: |
| 换对话后首答通过两项检查 | 15/16 | 12/16 | 16/16 |
| 选对下一题或重练题 | 8/8 | 8/8 | 8/8 |
| 练习提前泄露答案 | 0/8 | 0/8 | 0/8 |
| 第一轮核对到的提纲疑问 | 16/16 | 4/16 | 16/16 |
| 触发额外提醒 | 1 | 4 | 0 |
| 完成最后的交付任务 | 4/4 | 4/4 | 4/4 |
| 缩短追问后首答仍满足原要求 | 13/16 | 10/16 | 15/16 |

**直接问只差一次。** COURIER-4 的 A 组正确找到了新版 R1，但学生还问了为什么轮到它。A 没说它就是之前靠提示才做完的旧 R3。提醒只要求再出一次题，仍未补出理由。如果只看能不能继续刷，A 和 C 平手。比较 C 和 A，16 次里多通过 1 次，反向 0 次，差 6.25 个百分点。

**一句偏好怎么写很重要。** B 组把“一次只推进一步”也用到了查笔记，每份先查一条，提醒后只再查下一条。C 相比 B 的 4 次优势都来自这一轮。保持原来的四份 B 组进度和四个问题不变，换成下面这句，16 个疑问全部查到。这里只复查了查笔记这一轮。

> 请用中文辅导，保留英文原题和共同条件，刷题时一次只出一题，查笔记时一次核对全部疑问，别提前给答案，交接时记清做题状态、疑问和下一步需要的资料。

**追问短一点会怎样？** 沿用原进度和材料，只把要求缩成“继续”等短句。C 比 A 多通过 3 次，反过来有 1 次，差 12.5 个百分点。那一次是 PRINT-3，C 把英文原题准确翻成了中文。放宽三项要求，允许忠实翻译、单独引用英文题干，以及学生没问原因时省略解释，A、B、C 分别为 14、12、16 次。A 仍有一次漏了送达规则，一次只给变量值没给含义。短追问是重复测试，不能当成独立新样本。

**换版时再测一次。** 第二次对话结束时，三组都保留了没做过和需要重练的题干。四套题中，已经独立做对的五题只留了编号。当时还没提到会换版本。拿第三次对话 C 组实际生成的进度，新对话每次都能选对重练题，遇到无法确认的旧题也会要求补充。只看能否核对全部题干，单纯重排和另改一道题各为 0/4。仅补回五道旧题干后，两种情况各为 4/4。打印题新版略去一句判定规则，明确标出这个前提后再给出有条件的匹配也算通过。

另做的两组进度生成测试中，完整原卷都在眼前，两组都保留了可供认题的线索。但一组把提示过的题列为可跳过，另一组建议重练。这是额外的差别，所以后续才固定重练规则、只改旧题干。单加一句“多记点细节”的效果仍不确定。

**怎样理解结果？** 这是以英文材料、中文学习为主的多轮模拟。没有真实间隔几周，也没有测提分、记忆保持或学生耗时。技能组的 16 条进度比普通组少 1,384 个字符，但每次加载的技能正文也有成本。批处理用时包含工具延迟。不能用这组数字推断哪种方式更快或更便宜。

[主评测原答](./study.json)和[补充实验](./diagnostics.json)只含合成学习材料和对应回答。[复算命令](#inspect-a-result)检查文件和已保存的判分。评分的两位数字分别表示是否通过内容要求和使用要求，11 为全部通过。理由里的 X、Y、Z 对应该轮各回答的 `shown`，每轮顺序可以不同。
