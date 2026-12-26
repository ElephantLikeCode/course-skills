# 参与 Course Skills

[English](./CONTRIBUTING.md) · [适合第一次参与的任务](https://github.com/ElephantLikeCode/course-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) · [在线试用](https://skills.100elephants.top/)

如果 AI 在某一步偏离了你的要求，一个能复现的小例子就很有用。你也可以改进翻译、在手机上测试学习任务，或修复程序问题。

## 反馈问题

先查[已有 Issue](https://github.com/ElephantLikeCode/course-skills/issues)。如果还没有人报告，可以用中文、英文、西班牙语或日语[新建 Issue](https://github.com/ElephantLikeCode/course-skills/issues/new)。写清技能名和对话模式。遇到语言问题时，请分别注明界面语言、材料原文、希望的讲解语言和成品语言。试用页的问题请附浏览器和复现步骤，AI 回复的问题可以注明所用模型。

下面是用[模拟题库](./examples/practice.md) A2 编写的**虚构示例**。

> **使用场景**　`exam-simulator`，中文，普通对话。
>
> **我的提问**　“这里的 pooled 是什么意思？只解释这个词，不要提示。”
>
> **实际回复**　“合并后的平均数是 17。”
>
> **预期回复**　“这里指把两组数据合在一起算出的平均数。” 解释到这里就停，让我自己算。

Issue 和拉取请求（PR）会公开。请用虚构的输入或[仓库示例](./examples)，避免上传课件、考题、作业、队友消息、姓名、完整聊天记录和本地学习进度。

## 提交一次小修改

1. 挑一个[开放任务](https://github.com/ElephantLikeCode/course-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)，或复现自己遇到的问题。在对应 Issue 留言能减少重复劳动。
2. Fork 仓库，把自己的副本克隆到本机，从 `main` 新建分支。每个 PR 聚焦一个问题。
3. 修改源文件。各[技能目录](./skills)里有对应的 `SKILL.md`。试用页的布局和交互在 [template.html](./tools/starter/template.html)，[build.py](./tools/starter/build.py) 负责组装提示词和示例资料。界面文案、示例效果和追问在[四种语言的文本文件](./tools/starter/locales)里，请保持字段名和占位符一致。
4. 如果修改影响生成页，运行 `python tools/starter/build.py`，把重新生成的 `Course-Skills.html` 一起提交。只改生成的 HTML 会在下次构建时丢失改动。
5. 向原仓库的 `main` 提交 PR。关联 Issue，给出一个修改前后的例子，列出做过的检查。如果只试过一次 AI 对话，就说明这一次观察到了什么。

## 检查修改

在仓库根目录使用 Python 3.11 或 3.13 运行以下命令。试用页的检查只用到了标准库。

```sh
python tools/starter/build.py --check
python -m unittest discover -s tests -p "test_starter.py"
python -m unittest discover -s tests -p "test_picker_languages.py"
```

改动试用页后，请用浏览器打开本机重新生成的 `Course-Skills.html`。在桌面列表和手机菜单分别选择任务，切换语言，把复制出的文本粘贴到文本编辑器里，与「预览完整内容」逐项对照。这个检查不需要 AI 账号。

如果还涉及其他模块，运行 `python -m unittest discover -s tests`。四项 PDF 测试依赖 [PyMuPDF](https://pypi.org/project/PyMuPDF/)，未安装时会跳过。[持续集成](./.github/workflows/ci.yml) 会在 Linux 和 Windows 上运行完整测试。
