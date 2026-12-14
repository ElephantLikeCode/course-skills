# Course Skills

[简体中文](./README.zh-CN.md) · [Quick start](#quick-start) · [Try a study session](#resume-a-study-session) · [MIT](./LICENSE)

Five AI agent skills for university students. Pick up a lecture where you stopped, find gaps across your revision notes, and check the **actual ZIP** you are about to submit.

![In a synthetic report B leads 85% to 80%. On the same 80 cases A leads 90% to 85%. The other 20 cases are unresolved.](./docs/score-comparison.svg)

The [sample submission](./examples/submission.zip) claims that model B wins. Its README is in the wrong folder, and the two models answered different sets of questions. Can your agent catch both?

## Quick start

**Try the offline demo.** Run these commands with Python 3.9+ and Node.js 18.3+ installed. No account, model key or package install is needed for the demo.

```sh
git clone https://github.com/ElephantLikeCode/course-skills.git
cd course-skills
python demo.py
```

The command runs three local checks on synthetic files. It reports an unmapped page, finds a misplaced README, and recomputes accuracy directly from the CSVs inside the ZIP. [See the expected findings](./docs/walkthrough.md).

**Try the agent.** Open the cloned folder in a file-aware agent such as Codex. Paste this prompt to try the skills without installing them.

```text
Read skills/audit-submission/SKILL.md and skills/compare-eval-runs/SKILL.md.
Check examples/submission.zip against examples/brief.md.
Which claims can you verify from the files inside the ZIP?
Cite the evidence and leave the files unchanged.
```

## Pick a skill

| I want to… | Skill | What I get |
| --- | --- | --- |
| Ask about one confusing slide | [study-session](./skills/study-session/SKILL.md) | An explanation in my language, a guided lesson or a quiz, plus an optional checkpoint |
| Find what my handouts missed | [lecture-coverage](./skills/lecture-coverage/SKILL.md) | Original pages mapped across multiple guides, with deliberate skips and open questions kept separate |
| Look up a formula under time pressure | [exam-lookup](./skills/exam-lookup/SKILL.md) | A short reference, worked examples and a bilingual index with verified locations when available |
| Check the final files before submission | [audit-submission](./skills/audit-submission/SKILL.md) | Requirements matched to actual files, report sections and missing evidence |
| Verify an accuracy improvement | [compare-eval-runs](./skills/compare-eval-runs/SKILL.md) | Paired results, missing cases and an aggregate Markdown report for single-label classification |

## Install only what you need

Use the [Skills CLI](https://github.com/vercel-labs/skills) with a supported agent. The following examples list the available skills, install one for Codex, or select all five. Choose the command you need.

```sh
npx skills add ElephantLikeCode/course-skills --list
npx skills add ElephantLikeCode/course-skills --skill study-session -a codex
npx skills add ElephantLikeCode/course-skills --skill '*' -a codex
```

You can also copy individual folders from [skills](./skills) into your [Codex skills directory](https://learn.chatgpt.com/docs/build-skills). The scripts live with each skill. The examples and demo live in the repository. Keep a clone if you want to try them.

## Resume a study session

The last slide you saw, what you can explain on your own, and what made it into your notes are three different things. Keep them separate with a short Markdown checkpoint.

```text
Use $study-session with examples/lecture.md and examples/checkpoint.md.
Answer the open question in English. Stop before the next section.
Give me a short checkpoint I can bring to another conversation.
```

To turn that session into review materials, ask `$exam-lookup` for a one-page reference and a separate worked example. Use `$lecture-coverage` to check a finished set of notes against the original sources. [Try all five prompts and see their limits](./docs/walkthrough.md).

## Local tools and privacy

The Python and JavaScript helpers run locally without network calls. The AI client you choose may process files remotely. Keep private coursework outside this repository and use materials you are allowed to share. Follow your course's AI and assessment rules.

- PDF page counting optionally uses pypdf or PyMuPDF. A verified manual page count also works.
- A ledger records which pages have destinations. Check the actual content before claiming a topic is covered.
- A ZIP inventory checks paths. The agent still needs to read the submission and compare it with the brief.
- Missing predictions can change the winner. The demo computes worst and best cases under explicit assumptions. It does not test statistical significance.

Run the checks with `python -m unittest discover -s tests` and `node --test tests/compare-eval-runs.test.js`. For feedback, [open an issue](https://github.com/ElephantLikeCode/course-skills/issues) with a small synthetic example. Please keep course files and personal details private.
