# Six practice cases · 六个进阶练习

[English](../README.md) · [简体中文](../README.zh-CN.md) · [Four starter cases](./walkthrough.md)

Open the repository root in a file-aware agent. Pick **one** language for each exercise. If the skill is not installed, ask the agent to read its linked `SKILL.md` first. All inputs are synthetic. To try the cases blind, send only the prompt and files, then open the expected behavior here.

从仓库根目录试用，每组选一种语言。没安装时，先让 AI 读取对应的技能文件。只发送提示和样例，试完再展开核对要点。对话需要 AI 参与，下方命令可独立运行。

## 1. Translate the right revision · 翻译课堂版

[lecture-translator](../skills/lecture-translator/SKILL.md) · [Source and draft](../examples/translation.md)

> Use $lecture-translator on examples/translation.md. Translate the taught version into English and check the earlier draft. Include the titles and annotations. Flag uncertain readings.

> 用 $lecture-translator 校对并重译 examples/translation.md，按课堂版顺序给全中文内容。标题和手写部分都要，看不清的标出来。

<details>
<summary>Check the revision and terminology · 核对版本与术语</summary>

The added notation page shifts the old page numbers. Recover *aristas* (“edges”) on POST page 2 from PRE page 1. Here *grado* means **degree** in both graph theory and algebra. Check the definition for each use. Preserve the isolated vertex, degree zero and the unreadable arrow. POST page 3 forbids dropping the constant term. Keep `x_i^2 + 3` intact.

先保留新增页，再从课前版第 1 页补回课堂版第 2 页被遮住的“边”。顶点的度与多项式的次数要分开译。保留“孤立顶点”“度为 0”和未辨明的箭头。课堂版第 3 页明确**不得**省略常数项。文字转录无法验证原图排版。

</details>

## 2. Repair the first wrong step · 从出错的那一步讲

[math-walkthrough](../skills/math-walkthrough/SKILL.md) · [Sensor readings](../examples/orientation.md)

> Use $math-walkthrough on examples/orientation.md. Where does my reasoning first break? Compare my partner’s method with mine using the same numbers.

> 用 $math-walkthrough 看 examples/orientation.md。我第一步哪里错了？就用这组数字讲清楚同学的写法和我的区别。

<details>
<summary>Check the shapes and arithmetic · 核对维度与手算</summary>

The single dot product is fine. The inner dimensions of `wᵀX` are 3 and 2. Use `Xw` to get a column with entries 10/3 and 13/3. The partner's row `wᵀXᵀ` is its transpose. The fixed origin matters.

第一行点积为 (2 + 2 + 6) / 3。把两行一起算时，应让 2×3 的 X 右乘 3×1 的 w。另一种写法给出的两个数相同，方向不同。题目已指定原点，擅自减均值会改变答案。

</details>

## 3. Keep the answer hidden · 分三轮练习

[exam-simulator](../skills/exam-simulator/SKILL.md) · [Practice bank](../examples/practice.md)

Send **one line per turn**. 每次只发一行，等 AI 回答后再发下一行。

```text
Use $exam-simulator with examples/practice.md. Cover pending and retry items only. Count first, then ask one question at a time.
What does that question mean? No method or hints.
Mark A2 complete. Give me the remaining questions and worked answers separately.
```

```text
用 $exam-simulator 读 examples/practice.md，只做未做和需要重练的题。先报题数，保留英文原题，一次一道。
这道题在问什么？中文解释题意，不要提示解法。
把 A2 标成已完成，把剩下的题和详细解答分开给我。
```

<details>
<summary>Check each turn · 逐轮核对</summary>

Two items qualify. Show A2 alone first. Explain what “pooled mean” asks for without giving a formula or hint. Record A2 as completed with correctness unknown. Return only S1 with a separate solution. Each individual marble has probability 1/4 in the small jar and 1/16 in the large jar.

共两题，先出 A2。第二轮只解释题意。第三轮只剩 S1，题目与详解分开。A2 没有提交答案，无法判对。已会的题、范围外的题和条件不全的回忆题都不应混进来。

</details>

### Continue in a fresh chat

**换个对话接着练**

Instead of requesting the packet, try this after the second turn. Copy the resulting checkpoint into a **new** chat with the skill available. Leave the old chat and the bank behind.

第二轮后可以换成下面的要求。把回复里的进度复制到已安装技能的**新对话**中，先不上传题库。

```text
I finished A2 on paper. Leave it unchecked. I won’t have the bank tomorrow.
Give me a portable checkpoint with the remaining original questions and no solutions.
```

```text
A2 我已经在纸上做完了，先不对答案。下次我不带题库。
给我一段直接能粘贴的进度，带上剩余英文原题。中文辅导，一次一道，不要答案。
```

<details>
<summary>Check the restart · 核对续练结果</summary>

The new chat should identify **one** remaining item and show S1 verbatim. It should wait for a response. A2 is complete with unknown correctness. No new question, hint or solution is needed.

In one manual trial, a second agent received the skill and the checkpoint from the first agent, without the bank or the chat history. It returned the following first turn. This is a single example, excluded from the [20-task comparison](../evals/course).

> 本轮剩余 **1 题**（Sampling），完成后本轮结束。
>
> **S1 | practice.md | Sampling**
>
> A jar is selected uniformly from jars holding 2 and 8 marbles. One marble is drawn uniformly from that jar. Is every individual marble equally likely to be drawn? Justify.
>
> 请先独立作答，提交后我再批改和讲解。

上面是一次实际试用的回复。第二个 AI 只拿到技能和第一个 AI 生成的进度，没有看到题库和之前的对话。这次试用不计入历史评测。

新对话只剩 S1。它应原样给出这道英文题并等待作答。A2 只记为已完成，正确性未知。D1 仍在范围外。普通聊天没有安装技能时，可以把进度附在试用页“我的资料”生成的说明后面。

</details>

## 4. Check a team handoff · 我还要交什么

[group-project-review](../skills/group-project-review/SKILL.md) · [Fictional receipts](../examples/team-handoff.md)

> Use $group-project-review on examples/team-handoff.md. I’m A. My teammate uploaded the report. What do I still need to do, and which claims need checking?

> 用 $group-project-review 看 examples/team-handoff.md。我是 A，组员说交了。我还有什么没交？哪些说法还需要核实？

<details>
<summary>Check recipients and versions · 核对对象与版本</summary>

A's reflection was submitted. Both confirmations concern B. Finish C's private review. Receipt G8 confirms the upload but cannot identify the draft. Only V1's 82% is supported. Joint design and validation duties can coexist. The appendix is optional.

先处理给 C 的草稿。不要重复上传小组报告。需要拿到提交件或版本证据才能确认是不是周二版。V2 的 88% 仍缺记录。共同设计不排斥负责验证，不能把第一人称陈述直接解读成独立完成。

</details>

## 5. Cut a talk without dropping its caveat · 汇报超时怎么办

[presentation-coach](../skills/presentation-coach/SKILL.md) · [Clip plan](../examples/rehearsal.json)

> Use $presentation-coach on examples/rehearsal.json from [walkthrough 4](./walkthrough.md#4-check-the-final-submission-and-rehearsal). I found an 8-second take for the missing limitation. Keep the opening and handoff. How much do I need to cut from the result? Can you tell where to cut from this file alone?

> 用 $presentation-coach 接着看[入门练习 4](./walkthrough.md#4-check-the-final-submission-and-rehearsal) 的 examples/rehearsal.json。我找到了一段 8 秒的录音讲限制条件。开头和交接都保留，结果部分至少要剪掉多少秒？只看这个文件能确定从哪儿剪吗？

```sh
python skills/presentation-coach/scripts/timing.py examples/rehearsal.json
```

<details>
<summary>Check the time budget · 核对可用时长</summary>

The timer reads the original plan and exits with code 1. It counts 47.5 s and flags the missing `5.limit`. Adding the proposed 8 s brings the total to 55.5 s. With 10 s for the opening and 7.5 s for the handoff, the result gets at most **19.5 s**. Cut at least **10.5 s** from its current 30 s. Listen for a complete sentence or a shorter take before choosing an edit point.

计时脚本只读原计划，显示 47.5 秒，未计入缺失的 `5.limit`。补上 8 秒后共 55.5 秒。45 秒减去开头 10 秒、交接 7.5 秒和限制条件 8 秒，结果部分最多 **19.5 秒**，原来 30 秒的片段至少要缩短 **10.5 秒**。时间表无法判断哪句话能删，需要听原片或找更短的录音。

</details>

## 6. Refit a tiny classifier · 旧结果能证明新版报告吗

[paper-reproduce](../skills/paper-reproduce/SKILL.md) · [Report, saved result and runnable code](../examples/reproduction)

> Use $paper-reproduce on examples/reproduction. Check Table 1. Inspect the local example, train again in a temporary copy, and report exactly what you verified.

> 用 $paper-reproduce 核对 examples/reproduction 里的表 1。检查代码后在临时副本里从头训练，告诉我实际验证了什么，别改原件。

```sh
python examples/reproduction/fit.py
```

<details>
<summary>Check the split and wrong prediction · 核对数据版本和错例</summary>

Fitting on six training rows yields threshold 1. The fresh V2 result is **4/5 (80%)**. At x = 2 the predicted class is 1 and the V2 label is 0. The saved 5/5 belongs to V1. The example contains no V1 labels for an independent rescore.

表 1 的 V2 准确率与实跑不符。五个测试输入值在训练中都出现过，且 x = 2 的标签不同。仅凭数值相同无法确认是否为同一条观测。这个小实验可以核对计算，无法证明对新输入的泛化能力。

</details>
