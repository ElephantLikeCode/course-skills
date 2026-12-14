# Course Skills · 大学生学习与项目核查工具

[English](./README.md) · [选择技能](#选择一个技能) · [五个入门示例](./docs/walkthrough.md) · [六个进阶练习](./docs/practice-cases.md) · [MIT 许可证](./LICENSE)

11 个可以单独使用的大学学习技能。推导看不懂时，从你卡住的那一步讲起。刷题时先藏好答案。交项目之前，用准备提交的代码重新跑一遍，看看报告里的数字能不能复现。

![合成示例中，按各自作答的题计算，B 以 85% 领先 A 的 80%。只比较共同作答的 80 题，A 以 90% 领先 B 的 85%。完整 100 题的胜负仍未确定。](./docs/score-comparison.svg)

[模拟提交包](./examples/submission.zip)里的报告声称 B 领先 5 个百分点。仔细检查后会发现，B 少答了 20 题，换成双方都答过的 80 题，反而是 A 领先 5 个百分点。压缩包里还放错了一个文件。

## 先试一下

**不用 AI 也能跑的演示。** 准备 Python 3.9+ 和 Node.js 18.3+，运行下面的命令。演示只读取仓库自带的合成样例，无需登录、密钥或额外安装依赖。

```sh
git clone https://github.com/ElephantLikeCode/course-skills.git
cd course-skills
python demo.py --lang zh
```

它会查出复习记录里缺少对应位置的页、提交包里放错目录的 README，并直接从压缩包内的两份预测文件重新计算结果。

**让 AI 实际检查一遍。** 用能读取文件的客户端打开克隆后的目录，复制下面的提示，无需事先安装技能。

```text
请读取 skills/audit-submission/SKILL.md 和 skills/compare-eval-runs/SKILL.md。
对照 examples/brief.md 检查 examples/submission.zip。
报告里的哪些结论能从包内文件复算出来？逐项给出证据，别改原文件。
```

## 选择一个技能

**听课和复习**

| 想做什么 | 技能 | 结果 |
| --- | --- | --- |
| 只问一个卡点，或接着上次学 | [study-session](./skills/study-session/SKILL.md) | 按原材料答疑、分段讲解或出一道题，可留下能带到新对话的进度记录 |
| 翻译带手写批注的课件 | [lecture-translator](./skills/lecture-translator/SKILL.md) | 对齐课前版和课堂版，按语境校对标题、术语与公式，标出看不清的批注 |
| 弄清推导从哪一步开始出错 | [math-walkthrough](./skills/math-walkthrough/SKILL.md) | 沿用原题数字和记号，补出缺的步骤，再手算一项验证 |
| 复习资料分散在几份文件里 | [lecture-coverage](./skills/lecture-coverage/SKILL.md) | 逐页核对多份资料，区分主动跳过、没有记录和仍需核实 |
| 记得题型，想快速查到公式 | [exam-lookup](./skills/exam-lookup/SKILL.md) | 速查表、分步例题和双语索引。能检查成品时再标页码和栏位 |
| 只练还没做完或容易错的题 | [exam-simulator](./skills/exam-simulator/SKILL.md) | 按本次范围筛题，一次问一道，也能把题目和详解分开整理 |

**小组项目和交付**

| 想做什么 | 技能 | 结果 |
| --- | --- | --- |
| 组员已经上传，我还要交什么 | [group-project-review](./skills/group-project-review/SKILL.md) | 按人核对小组与个人任务，检查提交版本、互评对象和回执 |
| 汇报超时，只想改有问题的部分 | [presentation-coach](./skills/presentation-coach/SKILL.md) | 逐页组织讲稿，按实测片段分配时间，保留结论的限制条件和交接 |
| 拿最终代码包核实报告数字 | [paper-reproduce](./skills/paper-reproduce/SKILL.md) | 区分旧记录、重新评估和从头训练，说明实际验证到哪一步 |
| 不确定最终压缩包能否提交 | [audit-submission](./skills/audit-submission/SKILL.md) | 把要求对应到实际文件、报告位置和实验记录，列出冲突与缺失证据 |
| 模型分数变高了，想确认比较是否公平 | [compare-eval-runs](./skills/compare-eval-runs/SKILL.md) | 按 ID 对齐两份单标签分类结果，重算准确率，给出漏测范围及汇总报告 |

可以从[六个进阶练习](./docs/practice-cases.md)挑一个试试。每个都有中文提示和核对要点，例如连续三轮刷题、两张回执对应同一位组员，以及从头训练后对不上报告的准确率。其他五个技能见[入门示例](./docs/walkthrough.md)。

## 按需安装

下面三行分别用于查看清单、为 Codex 安装单个技能和全选。选择需要的一行即可。安装工具来自 [Skills CLI](https://github.com/vercel-labs/skills)。

```sh
npx skills add ElephantLikeCode/course-skills --list
npx skills add ElephantLikeCode/course-skills --skill study-session -a codex
npx skills add ElephantLikeCode/course-skills --skill '*' -a codex
```

也可按 [Codex 技能指南](https://learn.chatgpt.com/docs/build-skills)把 [skills](./skills) 下面所需的文件夹复制到个人技能目录。每个技能会自带所需的脚本。要运行示例，请同时保留一份完整仓库。

## 接着上次学习

“上次读到了哪里”“能不能独立做出来”“有没有写进复习资料”分开记。三件事未必同步。

```text
用 $study-session 读 examples/lecture.md 和 examples/checkpoint.md。
只解释我卡住的那个问题，中文讲，保留英文术语。先别往下讲。
最后给我一小段可以复制到下次对话的进度记录。
```

然后可以用 `$exam-lookup` 整理一页速查表和单独的分步例题。复习材料定稿后，用 `$lecture-coverage` 对照原课件检查漏项。

## 运行条件与边界

- 本地脚本不发起网络请求。AI 客户端可能远程处理你提供的文件。请把真实课程材料放在本仓库以外，遵守课程的 AI 使用和考试规定。
- 统计 PDF 页数可使用 pypdf 或 PyMuPDF，也可手动提供确认过的页数。覆盖表只能检查对应关系，内容仍要回看原件。
- 译稿版式检查脚本和对应的 PDF 测试需要 PyMuPDF（`python -m pip install pymupdf`）。脚本能提醒页数、尺寸或文本提取异常，翻译准确性与实际排版仍需对照原件核实。
- 压缩包清单检查文件路径。是否满足要求，还需要结合评分标准和文件内容判断。
- 比较结果的上下界只考虑漏测项可能答对或答错的情况，不能代替统计显著性检验。

测试命令为 `python -m unittest discover -s tests` 和 `node --test tests/compare-eval-runs.test.js`。欢迎用合成数据[反馈问题](https://github.com/ElephantLikeCode/course-skills/issues)，请不要上传真实课件、考题或个人信息。
