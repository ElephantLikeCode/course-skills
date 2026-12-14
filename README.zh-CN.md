<p align="center">
  <img src="./docs/course-skills.svg" width="100%" alt="Course Skills · 从听课复习到项目提交的大学学习技能">
</p>

<p align="center">
  <a href="./README.md">English</a>　·　<strong>简体中文</strong>　·　<a href="#先试一个技能">快速开始</a>　·　<a href="#技能清单">11 个技能</a>　·　<a href="./evals/course/README.md#中文说明">效果评测</a>　·　<a href="./LICENSE">MIT</a>
</p>

**拿自己的课件、练习题和项目来用。** 只想要一个提示时，先把答案藏好。换个对话，还能从上次卡住的地方继续。交项目之前，再查一遍最终压缩包里的代码能不能支撑报告结论。

## 先试一个技能

用 [Skills CLI](https://github.com/vercel-labs/skills) 给 Codex 安装刷题助手 [exam-simulator](./skills/exam-simulator/SKILL.md)。

```sh
npx skills add ElephantLikeCode/course-skills --skill exam-simulator -a codex
```

新开一个对话，附上[示例题库](./examples/practice.md)或自己的练习题，发下面这段话。

```text
用 $exam-simulator 带我练习这份题库。先挑没做完的题和需要重练的题。
保留英文原题，中文讲解。一次一道，等我答完再继续。
```

### 只给一个提示，先别公布答案

![学生问题意、尝试回答 15，助手只提示两间实验室的权重，没有给出答案。](./docs/practice-zh.gif)

*约 20 秒的[试用对话](./evals/README.md#中文说明)回放。首轮回复只展示题目，中文译自英文，画面和节奏经过重新编排。*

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

<details>
<summary><strong>其他安装方式</strong> · 查看清单、全部安装或手动复制</summary>

```sh
npx skills add ElephantLikeCode/course-skills --list
npx skills add ElephantLikeCode/course-skills --skill '*' -a codex
```

也可以按 [Codex 技能指南](https://learn.chatgpt.com/docs/build-skills)把 [skills](./skills) 里需要的文件夹复制到个人技能目录。技能自带所需脚本，演示和样例保存在仓库中。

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
| 准确率提高了，比较是否公平 | [compare-eval-runs](./skills/compare-eval-runs/SKILL.md) | 按 ID 对齐单标签分类的结果，重算准确率和漏测影响 |

[五个入门示例](./docs/walkthrough.md)　·　[六个双语进阶练习与核对要点](./docs/practice-cases.md)

## 报告里的 85% 真的赢了 80% 吗？

[模拟提交包](./examples/submission.zip)里的报告说 B 领先 5 个百分点。检查原始结果后发现，B 少答了 20 题。只比较双方都答过的 80 题，**A 反而领先 5 个百分点**。完整 100 题谁赢，证据还不够。

![运行本地演示，找到缺失的笔记位置、放错目录的 README 和共同样本上的排名反转。](./docs/audit-zh.gif)

*下方命令的实际输出节选，重新排版回放。[静态对比图](./docs/score-comparison.svg) · [GIF 制作方法](./tools/replays)*

准备 Python 3.9+ 和 Node.js 18.3+。克隆后可离线运行三项检查，无需模型密钥或额外安装依赖。

```sh
git clone https://github.com/ElephantLikeCode/course-skills.git
cd course-skills
python demo.py --lang zh
```

演示还会找到一页缺少笔记位置的讲义，以及 ZIP 中放错目录的 README。[查看预期结果](./docs/walkthrough.md)。

<details>
<summary><strong>让 AI 再核对一次提交包</strong></summary>

```text
请读取 skills/audit-submission/SKILL.md 和 skills/compare-eval-runs/SKILL.md。
对照 examples/brief.md 检查 examples/submission.zip。
报告里的哪些结论能从包内文件复算出来？逐项给出证据，别改原文件。
```

</details>

## 怎么判断技能好不好用

| 检查内容 | 本次观察 | 自己核对 |
| --- | --- | --- |
| 11 个技能、22 道中英文任务 | 满足全部检查项的回答，指定技能组 **65/66**，普通组 **48/66**。9 道题技能组通过次数更多，13 道持平。 | [完整回复、评分标准和局限](./evals/course/README.md#中文说明) |
| 最初的一道英文刷题请求 | 两组各 3 次都没提前给答案。技能组三次都保留原题，普通组三次均改写题干。 | [六份首轮回复](./evals/README.md#中文说明) |
| 脚本和样例 | 18 项 Python 测试和 5 项 Node.js 测试，包括合成 PDF 和从头拟合的小实验 | [测试文件](./tests) |

大部分差距集中在四道涉及题数、编号和跳过页记录的任务。这里测的是重复执行文字任务的表现，由 AI 评分。尚未测量自动选用技能、学生提分或节省的时间。[数学提示的三轮复测](./evals/course/README.md#中文说明)单独计算。

<details>
<summary><strong>自己跑检查</strong> · 需要的环境和验证范围</summary>

```sh
python evals/course/score.py --by-task
python evals/check_stem.py
python -m unittest discover -s tests
node --test tests/compare-eval-runs.test.js
```

前两条命令分别复算已保存的评分、检查题干。运行全部 PDF 测试需安装 PyMuPDF（`python -m pip install pymupdf`），否则会跳过其中四项。统计页数也可用 pypdf，或手动提供已确认的页数。

翻译排版需要查看成品，笔记覆盖要检查对应内容，ZIP 清单只能核对路径。准确率上下界仅反映漏测带来的不确定性，不能代替统计显著性检验。

</details>

**请保护自己的课程资料。** 辅助脚本在本地运行。AI 客户端可能把文件发送给远程服务。使用前请确认课程规定和材料的分享权限。

遇到技能处理不好的情况，欢迎用一份合成小样例[提交反馈](https://github.com/ElephantLikeCode/course-skills/issues/new)，附上实际回复和你的预期。
