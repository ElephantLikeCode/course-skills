# Contributing to Course Skills

[简体中文](./CONTRIBUTING.zh-CN.md) · [Good first issues](https://github.com/ElephantLikeCode/course-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) · [Try the picker](https://skills.100elephants.top/)

You can help by showing us one moment when the tutor stopped following your request. A two-line example is often enough. You can also improve a translation, test a study task on your phone, or fix a bug.

## Report a problem

Search [existing issues](https://github.com/ElephantLikeCode/course-skills/issues) first. If the behavior is new, [open an issue](https://github.com/ElephantLikeCode/course-skills/issues/new) in English, Chinese, Spanish or Japanese. Include the skill and chat mode. For a language issue, list the interface, source, expected explanation and any separate output language. For a picker issue, add the browser and the steps to reproduce it. For an AI response, name the model if you know it.

For example, here is a **fictional report** using question A2 in the [practice bank](./examples/practice.md).

> **Task** — `exam-simulator`, English, regular chat.
>
> **I asked** — “What does ‘pooled’ mean here? Just define the word. No hints.”
>
> **I got** — “The pooled mean is 17.”
>
> **I expected** — “It means the average across both groups taken together.” Stop there and let me solve it.

Issues and pull requests are public. Use invented inputs or the [sample files](./examples). Leave out course handouts, graded work, private messages, names, full chat logs, and local progress notes.

## Send a small change

1. Pick [an open task](https://github.com/ElephantLikeCode/course-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) or reproduce a problem you found. A short comment on the issue helps others avoid duplicating work.
2. Fork the repository, clone your fork, and create a branch from `main`. Keep one change per pull request.
3. Edit the source. Each [skill](./skills) has a `SKILL.md`. The picker's layout and behavior live in [template.html](./tools/starter/template.html). [build.py](./tools/starter/build.py) assembles the prompts and sample files. Edit interface text, example results and follow-ups in the [locale files](./tools/starter/locales). Keep matching message keys and placeholders across languages.
4. If the generated page changes, run `python tools/starter/build.py` and include the rebuilt `Course-Skills.html` in your pull request. Edits made only to the generated HTML will be lost on the next build.
5. Open a pull request against `main`. Link the issue, show one example before and after, and list the checks you ran. If you tested a single AI conversation, say which behavior you observed in that run.

## Check your change

Run these commands from the repository root with Python 3.11 or 3.13. The picker checks use only the standard library.

```sh
python tools/starter/build.py --check
python -m unittest discover -s tests -p "test_starter.py"
python -m unittest discover -s tests -p "test_picker_languages.py"
```

For a picker change, also open your rebuilt `Course-Skills.html` in a browser. Try the desktop task list and the mobile menu, switch languages, and compare **Preview copy** with what you paste into a text editor. No AI account is needed for this check.

For changes beyond the picker, run `python -m unittest discover -s tests`. The four PDF tests require [PyMuPDF](https://pypi.org/project/PyMuPDF/) and are skipped when it is unavailable. [CI](./.github/workflows/ci.yml) runs the full suite on Linux and Windows.
