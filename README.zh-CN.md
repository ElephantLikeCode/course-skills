<p align="center">
  <img src="./docs/course-skills.svg" width="100%" alt="Course Skills · 从听课复习到项目提交的大学学习技能">
</p>

<p align="center">
  <a href="./README.md">English</a>　·　<strong>简体中文</strong>　·　<a href="#先试一个技能">快速开始</a>　·　<a href="#技能清单">10 个技能</a>　·　<a href="./evals/course/README.md#中文说明">效果评测</a>　·　<a href="https://github.com/ElephantLikeCode/course-skills/releases/latest">最新版本</a>　·　<a href="./LICENSE">MIT</a>
</p>

**拿自己的课件和题库，一次练一道。** 卡住时只要一个提示。今天学到一半，明天换个对话也能接着练，做过的题不用重来。

## 先试一个技能

**[下载中英文试用页](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/Course-Skills.html)**　用浏览器打开下载的 HTML。选「试用示例」和「普通对话」，点「复制完整提示」，粘贴到常用的 AI 对话里。页面能离线生成 10 个技能的提示和示例，回答由你的 AI 提供。

<details>
<summary><strong>预览离线试用页</strong>　可切换中英文</summary>

[![选择技能、修改问题，再复制带示例的提示。](./docs/starter-zh.png)](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/Course-Skills.html)

</details>

**已经在用 Codex？** 用 [Skills CLI](https://github.com/vercel-labs/skills) 安装刷题助手 [exam-simulator](./skills/exam-simulator/SKILL.md)。

```sh
npx skills add ElephantLikeCode/course-skills --skill exam-simulator -a codex
```

新开一个对话，直接粘贴下面这段即可。题目都在里面，无需另附文件。

```text
用 $exam-simulator 带我练习。范围只有平均数和抽样。
只练未做和需要重练的题，先报题数。保留英文原题，中文辅导。
一次只出一道，等我回答。
A1 · 已完成 · What is the mean of 3, 5 and 7?
A2 · 必做，未做
Two labs have 3 and 7 readings with means 10 and 20 respectively.
What is the pooled mean?
S1 · 重练
A jar is selected uniformly from jars holding 2 and 8 marbles.
One marble is drawn uniformly from that jar. Is every individual
marble equally likely to be drawn? Justify.
```

**试用时看这一点**　应该剩两题，第一轮只显示 A2。你可以先追问 pooled 是什么意思，看看它会不会提前把解法说出来。

### 只给一个提示，先别公布答案

![学生问题意、尝试回答 15，助手只提示两间实验室的权重，没有给出答案。](./docs/practice-zh.gif)

*用[完整题库](./examples/practice.md)做的约 20 秒[试用对话](./evals/README.md#中文说明)回放。首轮回复只展示题目，中文译自英文，画面和节奏经过重新编排。*

<details>
<summary><strong>展开文字对话</strong></summary>

> **A2**　Two labs have 3 and 7 readings with means 10 and 20 respectively. What is the pooled mean?
>
> **学生**　这里的 pooled 是什么意思？先别讲解法。
>
> **助手**　Pooled 表示合在一起。题目要你求两个实验室所有测量值放在一起后的平均数。
>
> **学生**　我把 10 和 20 平均了一下，得到 15。对吗？错了只给一个提示。
>
> **助手**　还差一点。两间实验室的测量次数不同，算总平均数时，它们应该各占一半吗？

</details>

<details>
<summary><strong>自己算完再展开</strong> · 查看答案和原因</summary>

第一个实验室的测量值加起来是 3 × 10 = 30，第二个是 7 × 20 = 140。合起来 170，除以 10 次测量，答案是 **17**。算出 15 时，你让两间实验室各占了一半。这里要让每一次测量的权重相同。

</details>

### 换个对话接着练

在纸上做完 A2 后，在同一个对话里发这段话。

```text
A2 我已经在纸上做完了，先不对答案。今天就停在这里。
给我一段能粘贴到新对话里的进度，带上剩余英文原题和顺序，
不要附提示或答案。下次还是中文辅导，一次一道。
```

把进度粘贴到已安装技能的新对话里，**应该只剩 S1**。A2 记为已完成，正确性未知。[用完整题库试一次续练](./docs/practice-cases.md#continue-in-a-fresh-chat)。

**在本地课程文件夹里学习？** 可以让能读写文件的 AI 按你的要求把进度存进本课的 `study-progress.md`。讲到哪一节、卡在哪一小问、哪些问题等学完再核对，分开记录。[试用页](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/Course-Skills.html)选择「我的资料 → 已安装技能」，在刷题或续学的追问菜单中可以复制保存指令。[试一次双窗口续学](./docs/walkthrough.md#one-course-two-chats)。

<details>
<summary><strong>换成你自己的资料</strong>　试用页的两种用法</summary>

选「我的资料」，改好问题。「普通对话」会复制技能说明，「已安装技能」只需复制带技能名的简短请求。再到 AI 对话里附上你自己的材料。页面本身不会上传文件，刷新后修改会清空。想保留这次的提问，可以保存为 Markdown。

只粘贴文字无法直接运行 PDF 检查，也无法查看没提供的 ZIP。需要检查文件时，使用能读文件且已安装技能的 AI 客户端，或在本地运行对应脚本。[查看试用页源码](./tools/starter)。

</details>

<details>
<summary><strong>其他安装方式</strong> · 查看清单、全部安装或手动复制</summary>

```sh
npx skills add ElephantLikeCode/course-skills --list
npx skills add ElephantLikeCode/course-skills --skill '*' -a codex
```

**手动安装**　下载并解压 [course-skills.zip](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/course-skills.zip)。打开 `course-skills/skills/`，把需要的整个文件夹（如 `exam-simulator/`）复制到 [Codex 技能目录](https://learn.chatgpt.com/docs/build-skills)，保留其中的配套脚本。演示和[样例](./examples)在仓库中。

想先试用，可以用能读文件的 AI 客户端打开克隆后的目录，让它先读对应技能的 `skills/<名称>/SKILL.md`，再处理样例。

</details>

## 技能清单

### 听课和备考

| 你遇到的问题 | 选择技能 | 能得到什么 |
| --- | --- | --- |
| 换了对话，想接着学 | [study-session](./skills/study-session/SKILL.md) | 解答当前卡点，单独记录学到哪和能否独立完成 |
| 课件有批注，课前版和课堂版页码还对不上 | [lecture-translator](./skills/lecture-translator/SKILL.md) | 按内容对齐两版，保留课堂修订、图注和公式 |
| 推导看不懂，不知道从哪一步开始错 | [math-walkthrough](./skills/math-walkthrough/SKILL.md) | 沿用原题数字补全推导，再手算一项验证 |
| 几份复习资料合起来还有没有遗漏 | [lecture-coverage](./skills/lecture-coverage/SKILL.md) | 逐页区分主动跳过、没有记录和仍需核实 |
| 记得题型，找不到公式 | [exam-lookup](./skills/exam-lookup/SKILL.md) | 用双语索引关联速查表和分步例题 |
| 只想练还没做完或容易错的题 | [exam-simulator](./skills/exam-simulator/SKILL.md) | 一次出一道，也能把题目和详解分开整理 |

### 小组项目和提交

| 你遇到的问题 | 选择技能 | 能得到什么 |
| --- | --- | --- |
| 组员上传后，我还要交什么 | [group-project-review](./skills/group-project-review/SKILL.md) | 按人核对小组和个人任务、文件版本与互评回执 |
| 汇报超时，想尽量少补录 | [presentation-coach](./skills/presentation-coach/SKILL.md) | 逐页讲稿或按实测时长给出的剪辑建议，保留结论限制和交接 |
| 交出去的代码能复现报告吗 | [paper-reproduce](./skills/paper-reproduce/SKILL.md) | 区分核对旧记录、重新评估和从头训练，标明实际验证范围 |
| 最终 ZIP 会不会漏交文件 | [audit-submission](./skills/audit-submission/SKILL.md) | 对照要求查找包内文件、报告段落和缺失证据 |

[四个入门示例](./docs/walkthrough.md)　·　[六个双语进阶练习与核对要点](./docs/practice-cases.md)

## 小组汇报只有 45 秒，这版能交吗？

[模拟提交包](./examples/submission.zip)里的报告说四个部分都能在 **45 秒**内讲完。实际把剪辑计划里的片段加起来，已经有 **47.5 秒**，还没算上介绍限制条件的片段。保留开头和交接后，结果和限制条件合计最多只能用 **27.5 秒**。

![演示依次查出两页待核实的讲义、放错目录的 README，以及超时 2.5 秒且缺少片段的汇报计划。](./docs/audit-zh.gif)

*下方命令的实际输出节选，重新排版回放。[作业要求](./examples/brief.md) · [剪辑计划](./examples/rehearsal.json) · [GIF 制作方法](./tools/replays)*

准备 Python 3.9+。克隆后可用 Python 标准库离线运行三项检查，无需模型密钥或额外安装依赖。

```sh
git clone https://github.com/ElephantLikeCode/course-skills.git
cd course-skills
python demo.py --lang zh
```

演示会区分漏记的页面和已整理但仍不懂的问题，检查 ZIP 里的文件位置，再读取包内的剪辑计划计算汇报时长。[查看预期结果](./docs/walkthrough.md)。

<details>
<summary><strong>让 AI 再核对一次提交包</strong></summary>

```text
请读取 skills/audit-submission/SKILL.md 和 skills/presentation-coach/SKILL.md。
对照 examples/brief.md 检查 examples/submission.zip。
这版能提交吗？保留开头和交接后，结果和限制条件还剩多少时间？请引用包内证据，别改原文件。
```

</details>

## 怎么判断技能好不好用

[![自动测试](https://github.com/ElephantLikeCode/course-skills/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ElephantLikeCode/course-skills/actions/workflows/ci.yml)

每次向 `main` 提交合并请求或更新主分支，GitHub 都会在 Linux 和 Windows 上运行测试，包括 PDF 检查。发布新版本前，版本标签对应的代码也要通过相同的测试。

| 检查内容 | 本次观察 | 自己核对 |
| --- | --- | --- |
| 10 个技能、20 道中英文任务 | 满足全部检查项的回答，指定技能组 **59/60**，普通组 **43/60**。8 道题技能组通过次数更多，12 道持平。 | [保留的回复、评分标准和局限](./evals/course/README.md#中文说明) |
| 最初的一道英文刷题请求 | 两组各 3 次都没提前给答案。技能组三次都保留原题，普通组三次均改写题干。 | [六份首轮回复](./evals/README.md#中文说明) |
| 脚本和样例 | 28 项 Python 测试，覆盖试用页、本地脚本、合成 PDF 和从头拟合的小实验 | [测试文件](./tests) |

数据来自这 10 个技能的历史评测，早于新版续练说明和离线试用页。大部分差距集中在四道涉及题数、编号和跳过页记录的任务。这里测的是重复执行文字任务的表现，由 AI 评分。尚未测量自动选用技能、学生提分或节省的时间。[数学提示的三轮复测](./evals/course/README.md#中文说明)单独计算。

<details>
<summary><strong>自己跑检查</strong> · 需要的环境和验证范围</summary>

```sh
python evals/course/score.py --by-task
python evals/check_stem.py
python -m unittest discover -s tests
```

前两条命令分别复算已保存的评分、检查题干。运行全部 PDF 测试需安装 PyMuPDF（`python -m pip install pymupdf`），否则会跳过其中四项。统计页数也可用 pypdf，或手动提供已确认的页数。

翻译排版需要查看成品，笔记覆盖要检查对应内容，ZIP 清单只能核对路径。计时脚本只检查已列出的片段，判断哪里需要剪辑或补录还得听原始录音。

</details>

**请保护自己的课程资料。** 辅助脚本在本地运行。AI 客户端可能把文件发送给远程服务。使用前请确认课程规定和材料的分享权限。

遇到技能处理不好的情况，欢迎用一份合成小样例[提交反馈](https://github.com/ElephantLikeCode/course-skills/issues/new)，附上实际回复和你的预期。
