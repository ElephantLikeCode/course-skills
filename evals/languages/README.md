# Can I switch languages while studying?

A student starts in English, reads a bus-speed problem, then wants help with the wording in Chinese. They change **Explain in** and use **Copy follow-up**. The control prompt tells the tutor to keep the previous language. The picker asks for the selected explanation language. The question stays in English.

[Read the messages and replies](./cases.json) · [Browser check](../../tests/test_picker_languages.py) · [中文说明](#中文说明)

| Explanation in the requested language | Control prompt | Picker prompt |
| --- | ---: | ---: |
| English source, switch from English to Chinese | 0/4 | 4/4 |
| Chinese source, continue in Chinese | 4/4 | 4/4 |
| English source, continue in English | 4/4 | 4/4 |

**First messages.** We used one synthetic task per skill with three combinations of material and explanation language. The picker generated the same 30 first prompts for both conditions, so we collected one reply per prompt. All 10 English-to-Chinese, 10 Chinese-to-Chinese and 10 English-to-English replies used the expected language. A talk or quote could still be in a different language.

**Follow-ups.** We reused the same first message and reply within each pair. The four tasks were clarifying a question, locating a gap in notes, checking a study sheet and reviewing a ZIP listing. For a switch we selected Chinese in the English interface. For the two controls we used Auto in the interface opposite to the study language. The messages in the table are follow-ups only. See the first pair, based on `ash7`, for the bus question.

**How to read the records.** The first messages used My materials and Regular chat. Replace `{{guide}}` with the matching `guide` from the embedded catalog in [the tested picker](../../Course-Skills.html). The attachments are synthetic text. The follow-up field `first` points to the earlier exchange. Both chat modes use the same follow-up text. A browser check also tests the controls without calling an AI.

**Limits.** Three AI sessions answered the first messages in batches of ten. Two more sessions answered the paired continuations in batches of twelve, with one prompt from each pair per batch and both conditions represented in each session. An AI reviewer classified the explanation language separately from titles, quoted text, code and required output. Context within batches can affect replies. These small, targeted checks do not establish subject accuracy, learning gains or reliability across models.

## 中文说明

有同学先用英语刷题，看到公交车平均速度这道题后，想请 AI 用中文解释题意。对照提示要求 AI 沿用原讲解语言。网页上明确选择中文后，复制的追问会写清「用简体中文讲解」。原题仍为英文。

每个技能用一道模拟任务，分别试了英文材料中文学、中文材料中文学、英文材料英文学。两组共用 30 条首轮提示，每条只收集一次回答，三种组合的讲解语言各有 10/10 符合要求。

再从刷题、查漏、速查表和提交包核查中各取一例。每对追问共用相同的首轮对话。在英文界面从英文讲解切到中文，对照组 0/4、网页提示组 4/4 用中文回答。另两组使用与学习语言相反的界面，选择「自动」继续追问。两种提示在中中、英英两组都各为 4/4。

[原始记录](./cases.json)中，`first` 指向首轮对话，`before` 和 `after` 分别是对照提示和网页提示下的追问与回答。首轮分三批，追问分两批，每批都包含两种提示。同一批内共享上下文。AI 按讲解部分判定语言，单独保留的原题、文件名和指定语言的讲稿另看。这组检查只衡量讲解语言，未测量学习效果。
