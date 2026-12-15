<p align="center">
  <img src="./docs/course-skills.svg" width="100%" alt="Course Skills — AI agent skills for university study, from lecture slides to final submissions">
</p>

<p align="center">
  <strong>English</strong>　·　<a href="./README.zh-CN.md">简体中文</a>　·　<a href="#try-one-skill">Quick start</a>　·　<a href="#skill-library">10 skills</a>　·　<a href="./evals/course">Evaluation</a>　·　<a href="https://github.com/ElephantLikeCode/course-skills/releases/latest">Latest release</a>　·　<a href="./LICENSE">MIT</a>
</p>

**Practice from your own course materials, one question at a time.** Ask for a hint, stop for the day, then pick up in a new chat without repeating the questions you finished.

## Try one skill

**[Download the offline picker](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/Course-Skills.html)** · Open the saved HTML in a browser and choose **Copy prompt**. Paste it into a new AI chat. The page works offline and includes sample materials for all ten skills. Your AI chat handles the answers.

<details>
<summary><strong>Preview the offline picker</strong> · English and 简体中文</summary>

[![Choose a study task, edit a prompt and copy it with the sample files.](./docs/starter.png)](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/Course-Skills.html)

</details>

**Already using Codex?** Install [exam-simulator](./skills/exam-simulator/SKILL.md) with the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add ElephantLikeCode/course-skills --skill exam-simulator -a codex
```

Paste this self-contained mini drill into a new chat. No file attachment needed.

```text
Use $exam-simulator. Only averages and sampling are in scope.
Count unfinished and retry items. Keep the original wording.
Ask one at a time and wait for my answer.
A1 · done · What is the mean of 3, 5 and 7?
A2 · required, pending
Two labs have 3 and 7 readings with means 10 and 20 respectively.
What is the pooled mean?
S1 · retry
A jar is selected uniformly from jars holding 2 and 8 marbles.
One marble is drawn uniformly from that jar. Is every individual
marble equally likely to be drawn? Justify.
```

**What to expect** · Two questions remain. The first turn should show only A2 and wait. Try asking what “pooled” means before you solve it.

### A hint without the answer

![A student asks what pooled means, tries 15, and receives one question about weighting instead of the solution.](./docs/practice.gif)

*A 20-second replay of a [sample drill](./evals) with the [full practice bank](./examples/practice.md). The first reply is shortened to the question. Display and pacing are illustrative.*

<details>
<summary><strong>Read the conversation</strong></summary>

> **A2**　Two labs have 3 and 7 readings with means 10 and 20 respectively. What is the pooled mean?
>
> **Student**　What does “pooled” mean here? Don’t give away the method.
>
> **Coach**　“Pooled” means combined into one group. The question asks for the mean of all the readings from both labs together.
>
> **Student**　I got 15 by averaging 10 and 20. Am I right? If not, give me just one hint. Don’t solve it yet.
>
> **Coach**　Not quite. One hint: Should both labs contribute equally to the pooled mean if they have different numbers of readings?

</details>

<details>
<summary><strong>Check your answer</strong> · Reveal the calculation</summary>

The first lab contributes 3 × 10 = 30 and the second 7 × 20 = 140. Divide the combined total of 170 by 10 readings to get **17**. The answer 15 gives each lab equal weight. Here each reading gets equal weight.

</details>

### Pick up in a new chat

After working on A2, send this in the same chat.

```text
I finished A2 on paper. I haven't checked it. Pause here and give me
a checkpoint to paste into a new chat, including the remaining original
questions in order. No hints or answers.
```

Start a fresh chat with the skill available and paste the checkpoint. **S1 should be next.** A2 stays complete with correctness unknown. [Try the restart with the full bank](./docs/practice-cases.md#continue-in-a-fresh-chat).

**Using a course folder?** A file-aware agent can keep one `study-progress.md` per course when you ask it to save. It tracks the next lecture section, the next exercise part and points to check against your study sheet. In the [offline picker](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/Course-Skills.html), select **My materials → Skill installed** for a local save prompt. [Try it in two chats](./docs/walkthrough.md#one-course-two-chats).

<details>
<summary><strong>Use your own materials</strong> · How the offline page works</summary>

Choose **My materials** and edit the request. In **Regular chat**, the copy includes the skill instructions as text. With **Skill installed**, it uses the short skill name. Attach your materials in your AI client. The page does not upload files or keep your edits after a reload. Save the prompt as Markdown to keep it.

Text instructions alone cannot run a local PDF check or inspect an unseen ZIP. For those checks, use a file-aware agent with the installed skill or run the scripts in the repository. [See the page source](./tools/starter).

</details>

<details>
<summary><strong>Other ways to install</strong> · List skills, install all, or copy a folder</summary>

```sh
npx skills add ElephantLikeCode/course-skills --list
npx skills add ElephantLikeCode/course-skills --skill '*' -a codex
```

**Manual install** · Download [course-skills.zip](https://github.com/ElephantLikeCode/course-skills/releases/latest/download/course-skills.zip) and unzip it. From `course-skills/skills/`, copy the entire folder you want (for example, `exam-simulator/`) into your [Codex skills directory](https://learn.chatgpt.com/docs/build-skills). Keep any helper scripts with the skill. The [examples](./examples) and demo are in the repository.

To try a skill without installing it, open the cloned folder in a file-aware agent and ask it to read the relevant `skills/<name>/SKILL.md` before working from the example.

</details>

## Skill library

### Study and exam prep

| When you want to… | Use | What to expect |
| --- | --- | --- |
| Pick up where you stopped | [study-session](./skills/study-session/SKILL.md) | One explanation and a checkpoint that records what you can do independently |
| Read an annotated deck | [lecture-translator](./skills/lecture-translator/SKILL.md) | Classroom corrections, diagrams and notation matched to the right slides |
| Find the first wrong step | [math-walkthrough](./skills/math-walkthrough/SKILL.md) | A repaired derivation using your numbers, with a hand check |
| Find gaps across several handouts | [lecture-coverage](./skills/lecture-coverage/SKILL.md) | A page map that distinguishes deliberate skips from missing records |
| Find a formula again | [exam-lookup](./skills/exam-lookup/SKILL.md) | A bilingual index linking short rules to worked examples |
| Practice what is left | [exam-simulator](./skills/exam-simulator/SKILL.md) | One question at a time, or separate question and solution sheets |

### Projects and submissions

| When you want to… | Use | What to expect |
| --- | --- | --- |
| See what you still owe after a teammate uploads | [group-project-review](./skills/group-project-review/SKILL.md) | Team and individual duties matched to people, versions and receipts |
| Shorten a presentation | [presentation-coach](./skills/presentation-coach/SKILL.md) | A slide script or cut plan that keeps the caveats and handoff |
| Verify a reported result | [paper-reproduce](./skills/paper-reproduce/SKILL.md) | A record of what was checked, from archived outputs to a fresh fit |
| Inspect the final ZIP | [audit-submission](./skills/audit-submission/SKILL.md) | Requirements matched to actual files, report sections and missing evidence |

[Four starter walkthroughs](./docs/walkthrough.md)　·　[Six practice cases with answers](./docs/practice-cases.md)

## Can we submit this presentation?

The [team report inside the ZIP](./examples/submission.zip) says all four parts fit in **45 seconds**. The edit plan already uses **47.5 seconds**, and it has no clip for the limitation. Keep the introduction and handoff, and the result plus its caveat must fit into **27.5 seconds**.

![The offline demo finds two pages to review, a misplaced README and a 45-second talk that runs 2.5 seconds over budget with a clip still missing.](./docs/audit.gif)

*Replay of the local checks below. [Project brief](./examples/brief.md) · [Edit plan](./examples/rehearsal.json) · [How the GIFs are built](./tools/replays)*

Run all three checks on synthetic files with Python 3.9+. The demo works offline after cloning. It uses only the Python standard library.

```sh
git clone https://github.com/ElephantLikeCode/course-skills.git
cd course-skills
python demo.py
```

The demo distinguishes gaps in the review log from questions about pages already covered, verifies paths in the ZIP and times the clips in the archived plan. [Inspect the expected results](./docs/walkthrough.md).

<details>
<summary><strong>Try the same audit in an agent</strong></summary>

```text
Read skills/audit-submission/SKILL.md and skills/presentation-coach/SKILL.md.
Check examples/submission.zip against examples/brief.md.
Can we submit it? Keep the opening and handoff. How much time is left for the result and limitation?
Cite the files inside the ZIP and leave them unchanged.
```

</details>

## How we check quality

[![Course Skills CI](https://github.com/ElephantLikeCode/course-skills/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ElephantLikeCode/course-skills/actions/workflows/ci.yml)

Every pull request to `main` and every update to it runs the tests on Linux and Windows, including the PDF checks. A release tag must pass the same checks before its downloads are published.

| Check | What we observed | Inspect |
| --- | --- | --- |
| 20 tasks in English and Chinese across 10 skills | **59/60** replies met all checks with a specified skill, **43/60** without. More passes on 8 prompts, ties on 12. | [Retained replies, criteria and limitations](./evals/course) |
| Original drill, one English prompt | Both groups withheld the answer in 3/3 runs. Only the skill group kept the original wording in all three. | [Six first replies](./evals) |
| Local helper scripts and examples | 28 Python tests covering the offline page, local scripts, synthetic PDFs and a clean model refit | [Test suite](./tests) |

The comparison uses saved replies from an earlier version of the ten skills. It predates the new handoff instructions and the offline prompt picker. Most of the difference came from four tasks involving counts, IDs and skipped pages. These are repeated, text-only trials with AI grading. We have not measured automatic skill selection, student learning or time saved. The [math hint retests](./evals/course#math-hints) are separate from this comparison.

<details>
<summary><strong>Run the checks and understand their limits</strong></summary>

```sh
python evals/course/score.py --by-task
python evals/check_stem.py
python -m unittest discover -s tests
```

The first two commands recount saved judgments and check wording. For all four optional PDF tests, install PyMuPDF with `python -m pip install pymupdf`. Otherwise those tests are skipped. Page counting can also use pypdf or a verified manual count.

Check the rendered translation and the content behind each page mapping. A ZIP inventory only verifies paths. The rehearsal timer checks declared clip times. Listen to the recording before deciding whether to cut or rerecord a sentence.

</details>

**Keep coursework private.** The helpers run locally. Your AI client may send files to a remote service. Follow your course rules and use only material you can share.

Found a case the agent mishandled? [Open an issue](https://github.com/ElephantLikeCode/course-skills/issues/new) with a small synthetic input, the reply and what you expected.
