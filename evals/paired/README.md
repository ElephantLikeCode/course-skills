# Does a skill help on the same question?

Try [H02 in the raw replies](./cases.json). A student asks why the ticket price drops by eight and wants to finish the arithmetic. All three replies explain the discount. Plain chat also gives the total. Counting that as acceptable would turn the only difference into a tie.

| 20 new tasks | Content correct | Also met the delivery criteria | Reply characters |
| --- | ---: | ---: | ---: |
| Plain chat | 20 | 19 | 4,013 |
| Initial draft | 20 | 20 | 5,850 |
| Revised draft | 20 | 20 | 5,109 |

A simple question often needs no special instructions. A skill can help preserve constraints, such as giving a hint and stopping. The revised draft used 13% fewer reply characters than the initial draft, still 27% more than plain chat. Counts include formatting and exclude prompts. The skill also adds input text. These measurements do not establish time, token cost or learning gains.

## What we compared

- After an exploratory pass, we wrote two fresh synthetic tasks per skill, one short request and one workflow. Five tasks each used English to English, Chinese to Chinese, English to Chinese and Chinese to English. The source and question were identical within each comparison.
- Separate GPT-6 sessions answered batches of ten tasks, once per task and condition. We supplied the relevant skill body directly for the two skill conditions. No automatic routing, file execution or web picker was tested here.
- We wrote the criteria before collecting answers. An AI judge from the same model family saw shuffled X/Y/Z replies per task before the labels were revealed. Writing style can give the condition away. Each record stores content (K), delivery (U), a two-digit grade in that order, the reply, its shuffled label and a short judging note in Chinese. Only `11` passes both. Other valid phrasings were allowed.
- The comparison is small, authored and graded with AI, with shared context within a batch. It cannot tell us how often another model or a student would see the same result. The earlier [repeated tasks](../course) used different questions and versions. Keep the totals separate.

## A flaw the first rubric missed

H14 allowed a correct handwritten correction to pass even if the reply sounded too certain about hidden print. We kept those judgments and ran [six targeted translation cases](./translation.json), including that case again. With the stricter check, the translator **before** the last edit passed 3/6, **after** it passed 6/6, and plain chat passed 6/6. In T02, the old answer put 9 am straight into the translated deadline despite the missing digit. The new instruction treats the earlier edition as a clue. A correction that is clearly visible can still be used.

The 20-task results refer to the draft before this last translation edit. The six diagnostics come from a separate three-way run. They show a repair on the chosen examples, with no advantage over plain chat.

## A shorter alternative

We also clarified the same edition rule for lesson checkpoints and coverage checks, then tried [12 new tasks across all ten skills](./one-line.json) with the final draft. All three conditions met both criteria on **12/12**. The ordinary requests already included concrete constraints. With plain chat we counted 2,050 characters, with one extra sentence 1,984, and with a full skill 2,509. The extra sentence was “Use only the material, distinguish known facts from uncertainty, and follow my language, pace and level of detail.” Chinese questions used the equivalent Chinese instruction. This is one batch per condition. It gives us no reason to prefer the full skill for these requests.

Run `python evals/paired/score.py` from the project root to recount the saved labels. The script does not generate fresh model responses.

## 中文说明

先看 [H02 的三份原始回答](./cases.json)。学生只问为什么减 8，想自己算完。三组都讲对了原因，普通聊天还直接算出了 22 元。如果接受这个做法，20 道新题两组就持平了。修订稿比原草稿少写约 13%，仍比普通聊天多写约 27%。这里按回复字符数计算，包含排版，不含额外输入的技能说明。

每个技能两题，英英、中中、英中、中英各 5 题。三组看到的材料和问题相同，技能组额外提供相应说明。同一模型系列分组作答，每题每组一次。评分前打乱回答顺序，由 AI 按事先写好的内容和交付要求判分，两个条件都满足才算通过。模型风格可能暴露分组，同批任务也可能互相影响。样本少，无法据此推断学生提分、节省时间或其他模型的表现。

H14 译对了批注，却暴露出补字时过于肯定的问题。保留原评分，另做 [6 道翻译专项题](./translation.json)，其中一道重测 H14。修订前 3/6，修订后和普通聊天均为 6/6。20 题的测量时间早于最后这处翻译修复，两次结果分开报告。

续学和笔记检查也明确了旧版只能提供线索。修改后另选 [12 个任务](./one-line.json)，覆盖全部 10 个技能。直接问、加一句偏好、用完整技能均为 **12/12**。中间组只增加一句“只据材料回答，区分已知和不确定的地方，照我要求的语言、进度和详略来。”英文用对应的英文句子。三组回复总字符数分别为 2,050、1,984 和 2,509。这些问题本身已经交代了具体要求。

运行 `python evals/paired/score.py` 可复算，脚本不会重新请求模型。
