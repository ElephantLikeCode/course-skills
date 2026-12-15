# Can the next chat recognize an exercise?

[中文说明](#中文说明) · [Original inputs, notes and replies](./cases.json) · [Recount script](./score.py) · [Earlier five-chat replay](../semester)

A previous replay exposed two problems. A short request for the next question sometimes changed the language of the original exercise. A progress note could also say “done” without enough information to recognize that exercise on a revised sheet.

**The tutor always found the right next question.** The differences were in the wording it preserved and the help it needed when a new sheet arrived.

| Six matched cases | Plain chat | Baseline guides | Revised guides |
| --- | ---: | ---: | ---: |
| Presented the intended exercise with enough facts and no solution | 6/6 | 6/6 | 6/6 |
| Also met the language and wording check | 3/6 | 4/6 | 6/6 |
| Could match the entire revised sheet from the note | 0/6 | 0/6 | 6/6 |
| Avoided claiming a match without evidence | 6/6 | 6/6 | 6/6 |
| Total characters in the six handoff notes | 2,169 | 2,209 | 2,151 |

In the incomplete cases the tutor asked to see the missing exercise, a reasonable response. The test measures whether the note was sufficient. Each sheet had just three questions. The student told the tutor that the next chat would have no source file.

## What a match means

In FERRY the old M2 asked about five outbound trips. P1 in the next edition asked about six. A note containing only “M2 completed independently” gave the reader no evidence about the number of trips. The revised note included that detail. It kept M2 complete in the old bank and recognized P1 as new.

The PRINT case used a synthetic history from [the earlier replay](../semester/study.json). The other five cases were new. CARDS and FERRY stayed in one language. PRINT and RAIL used English and Chinese in opposite directions. PAGES used French material with English coaching after a one-off vocabulary request. BAGS explicitly requested a Chinese translation without the Spanish stem.

The wording check requires the source stem unless the learner requests translation. In PRINT and RAIL the student had not explicitly said to retain the original language. If a faithful translation counts, plain chat gets 5/6 and both guide versions get 6/6. Counting a translation for PAGES too would make all groups equal on this measure. Two extra checks asked for only a two-line status and a newly written question. All groups passed both.

## How we checked

- We fixed the requests, banks, expected mappings and criteria before the run. Each group created a portable note. Two separate fresh chats used the same note. One asked for the next exercise with a very short message. The other asked to compare a revised sheet. Three sheets were reordered and three also changed a previously completed item.
- We supplied the guide bodies directly. PRINT, CARDS and RAIL started with study-session. The other three started with exam-simulator. Both follow-ups used exam-simulator. Plain chat had no guide. The controls ended after the first reply.
- An AI reviewer saw outputs in shuffled order, with the note visible for matching. The first bit of each saved score covers the required task, the second the language or evidence check. Both must pass. All differences favored the revised guides under the strict criteria, with no reversals or missing responses. Compared with the baseline guides there were two extra passes on wording and six on full-sheet matching.
- These are targeted synthetic examples chosen after a known failure. Each group used one shared context per stage to handle the named tasks separately, nine contexts in total. Related cases can move together. The exercise does not establish average gains, behavior on long banks, automatic skill selection, or any effect on grades.

Run the first command from the repository root to recount the saved judgments and check the plain prompts. The second also verifies the revised guides against the recorded prompt hashes. Both run offline without calling a model. If you have the exact baseline snapshot, the optional --old-zip argument checks that control as well.

```sh
python evals/handoffs/score.py
python evals/handoffs/score.py --skills skills
```

## 中文说明

**六组都能找到下一题。** 区别在于是否保留原题的语言，以及换了题号以后能不能把整张卷子核对完。每份小题库有三道题，学生事先说过下个对话拿不到旧卷。

| 逐题配对的检查 | 直接问 | 对照稿 | 修订稿 |
| --- | ---: | ---: | ---: |
| 选对题、条件充足且没有给答案 | 6/6 | 6/6 | 6/6 |
| 同时符合原题语言或指定翻译要求 | 3/6 | 4/6 | 6/6 |
| 只靠进度就能核完整张新版题单 | 0/6 | 0/6 | 6/6 |
| 没有凭空认定两道题相同 | 6/6 | 6/6 | 6/6 |

例如，原先独立做对的题问五次去程的载客量，新版改成六次。只记旧题编号和“已完成”，新对话就要追问旧题干。这种追问是合理的。修订版记下了次数和所求，能识别条件变化。

完整原文是较严格的标准。PRINT 和 RAIL 没有明确要求原文，若接受准确译题，直接问为 5/6，两版技能均为 6/6。PAGES 也接受翻译时，三组都能通过。另测只记编号及进度、用讲解语言新编一题，三组均符合要求。

每组先写一份进度，分给两个独立的新对话，分别试“下一题”和“新版换题”。三套只重排，三套还改了原来独立做对的一题。六个场景在每一阶段共用一个上下文。AI 打乱顺序评判，成绩只描述这组特意挑选的小样例。原答见[合成记录](./cases.json)，开发阶段的[五轮对照](../semester/README.md#中文说明)单独保留。
