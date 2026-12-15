"""Build the single-file study prompt picker from tracked, synthetic inputs only."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUT = ROOT / "Course-Skills.html"
EXAMPLES = ROOT / "examples"


def read(path):
    return path.read_text(encoding="utf-8").strip()


def followups(skill, default):
    # Each option is a message a learner can send after the first turn.
    options = {
        "exam-simulator": [
            dict(label=["Clarify the question", "只解释题干"],
                 text=["I’m stuck on the wording of this part. What am I being asked to find? Explain the key words and stop before giving a method or answer.",
                       "我没读懂的是这一小问的题干。把关键词、已知条件和它要我求什么讲清楚，先别给思路或答案。"]),
            dict(label=["Check one step", "只核对这一步"],
                 text=["Check only the step I just wrote. If it is wrong, give me one hint. Leave the rest for me.",
                       "跟着我的思路，只核对刚才这一步。错了就给一个提示，后面留给我自己算。"]),
            dict(label=["Separate the answer key", "剩题和详解分开"],
                 text=["Give me the unfinished parts and retries only. Keep their original wording and shared givens. Put worked answers in a separate section using the same IDs.",
                       "只整理没做完的小问和要重练的题，保留原题和共用条件。题目单独放，答案和步骤另放一份，编号对应。"]),
            dict(label=["Checkpoint for chat", "留一份可粘贴的进度"], text=default),
            dict(label=["Ask to save progress", "请 AI 保存到本课目录"],
                 text=["Pause here. Save my practice progress in the current course folder, using my existing note or study-progress.md. Include the last checked part, the next original question ID, retries and any standing language preference. Preserve my lesson position and points for the study sheet. If you cannot write locally, give me a note to copy.",
                       "先停一下。请把刷题进度保存到本课目录已有的进度文件，没有就用 study-progress.md。记到具体小问，分清核对过、只问题意和需要重练。若有固定的讲解语言也记下。保留讲课位置和提纲待补项。不能写文件就给我可复制的文字。"], local=True),
        ],
        "study-session": [
            dict(label=["Pick up the lesson", "接着往下讲"],
                 text=["Go back to where we paused before my side question. Cover the next complete idea in the same edition, then wait for me.",
                       "回到刚才插问前停下的地方，沿用那份课件，按内容讲完下一个完整概念就停。"]),
            dict(label=["Keep this for later", "先记着，学完再补"],
                 text=["Keep the point I just asked about on a list for the end of this chapter. Note the source and what needs checking. Leave the study sheet unchanged for now.",
                       "刚才我卡住的这点先记在对话里，带上出处。等这一章学完，再核对是否需要补进提纲。现在不改文件。"]),
            dict(label=["Checkpoint for chat", "留一份可粘贴的进度"], text=default),
            dict(label=["Ask to save progress", "请 AI 保存到本课目录"],
                 text=["Save my place in the current course folder, using my existing progress note or study-progress.md. Record the next section, independent work, deferred questions and any standing language preference. Preserve my practice progress. If local saving is unavailable, give me a note to copy.",
                       "请在本课目录保存进度，沿用我原来的进度文件，没有就用 study-progress.md。写清下次从哪段讲、哪些是我自己做过的、哪些是之后要核对的提纲问题。若有固定的讲解语言也记下。保留刷题进度。不能写文件就给我可复制的文字。"], local=True),
        ],
        "exam-lookup": [
            dict(label=["Locate past questions", "追问的内容写在哪了"],
                 text=["Check my earlier questions against the actual sheet. Where is each one covered? Distinguish a formula from the explanation I asked for. Only check, no edits.",
                       "我之前问的那几处，提纲里到底写了没？逐条给具体位置。只有公式、没写我问的原因要单列。现在只查，不改文件。"]),
            dict(label=["Review gaps only", "临考只看漏项"],
                 text=["I have very little time. Compare the supplied material with my sheet and explain only the points I cannot look up or have flagged as confusing. Keep the original terms.",
                       "时间不多了。对照原材料和提纲，只讲我标过没懂或在提纲里查不到的地方，保留原文术语。"]),
            dict(label=["Check the index", "核对索引"], text=default),
        ],
    }
    return options.get(skill, [])


def case(skill, label, source, ask, own, follow):
    guide = read(ROOT / "skills" / skill / "SKILL.md").split("\n---\n", 1)[1].strip()
    materials = {}
    for name in source:
        if name == "submission.zip":
            with ZipFile(EXAMPLES / name) as archive:
                for entry in ("report.md", "docs/README.md", "rehearsal.json"):
                    materials["submission.zip / " + entry] = archive.read(entry).decode("utf-8").strip()
        else:
            materials[name] = read(EXAMPLES / name)
    # Only these synthetic files have matched editions. Never scan the learner's folders.
    parallel = {"practice.md", "lecture.md", "checkpoint.md", "orientation.md"}
    zh = {name: read(EXAMPLES / "zh" / name) for name in source} if set(source) <= parallel else {}
    return dict(id=skill, label=label, materials=materials, zhMaterials=zh, ask=ask, own=own, follow=follow,
                options=followups(skill, follow), guide=guide)


def catalog():
    return [
        case("study-session", ["Study a lesson", "学习课件与续学"], ["lecture.md", "checkpoint.md"],
             ["Use section 2 to explain why we cannot simply average the two group means here. Keep the original terms. Skip the quiz and leave a short note for next time.",
              "结合讲义第 2 节解释，为什么这里不能把两组的平均数直接再平均？保留关键术语，先别出题。最后写两行进度，方便下次接着学。"],
             ["Start with the first idea in my materials, or resume from my notes if I include them. Use an example and cite the section. Wait for me before moving on. Do not quiz me unless I ask.",
              "从课件的第一个概念开始讲。如果我附了上次的进度，就从那里继续。请举个例子，标出出处，等我说“继续”再往下讲。除非我要求，先别出题。"],
             ["Leave a checkpoint for a new chat with my place, independent work, questions to revisit and next step. Record my coaching language separately. Preserve the original wording of any pending exercise unless I requested a translation.",
              "给下个对话留份进度，写清学到哪、独立做过什么、待核对的疑问和下一步。单独注明讲解语言。没做完的题保留原文，除非我要求译题。"]),
        case("lecture-translator", ["Translate slides", "课件翻译"], ["translation.md"],
             ["Translate the slides as taught and correct the earlier draft. Match pages by content, keep the figure labels and flag unreadable annotations.",
              "按课堂版顺序翻译课件并纠正旧稿。按内容对齐两版，保留图中标注和手写内容，标出看不清的地方。"],
             ["Translate the supplied pages. Keep slide references, terms, formulas, figure labels and handwritten corrections. Mark where anything is illegible.",
              "逐页翻译，保留原文术语、页码、公式、图片标注和手写修订。看不清的地方标明位置。"],
             ["Recheck the titles, negations, corrections and figure labels against the source.",
              "逐项回查标题、否定词、课堂修订和图中标注，列出仍需核实的位置。"]),
        case("math-walkthrough", ["Check a derivation", "推导卡点"], ["orientation.md"],
             ["Find the first invalid step in my draft. Use the same numbers to compare my method with my partner’s and check one entry by hand.",
              "我第一步哪里错了？沿用这组数字，对比同学和我的写法，手算一项验证。"],
             ["Find the first risky step in my work. Give me one concrete hint using my notation. Let me try again before showing the solution.",
              "沿用我的符号，定位最先可能出错的一步。只给一个具体提示，先别算出答案。"],
             ["Check my revised step against the original assumptions. Explain only the first remaining issue.",
              "按原题的假设核对我改的这一步。如果还有问题，只讲第一处。"]),
        case("lecture-coverage", ["Find gaps in notes", "复习查漏"], ["review.json"],
             ["Reconcile the page counts from this log. Separate gaps, unresolved coverage, deliberate skips and learner questions.",
              "核对记录里的每一页。把没记录、覆盖待核实、主动跳过和我仍有疑问的页面分开说。"],
             ["Compare my handouts together against the source decks. List unaccounted pages separately from questions I still have.",
              "合并检查我的多份复习资料，对照原课件逐页查漏。已经收录但我仍没弄懂的问题单独列。"],
             ["Give me the first thing to verify and the precise source location I need next.",
              "接下来先核对哪里？请给出资料名、具体位置和需要确认的内容。"]),
        case("exam-lookup", ["Make a study sheet", "速查表与例题"], ["lecture.md", "checkpoint.md"],
             ["Turn my open question into one rule, a worked example and a matching index entry for home study. Give all three the same ID.",
              "围绕我的疑问做一条速查规则、一条例题和一个检索入口，三处用相同的编号。用于平时复习。"],
             ["Organize my notes into a quick reference and worked examples. Link each rule, example and index entry with the same ID.",
              "把材料整理成速查表和分步例题。每个考点的公式、例题和索引沿用同一个编号。"],
             ["Check that every index entry leads to the right rule and example without inventing page numbers.",
              "检查每一条索引能否找到对应的规则和例题。还没排版时不要猜页码。"]),
        case("exam-simulator", ["Practice questions", "刷题与续练"], ["practice.md"],
             ["Count the unfinished and retry items in scope. Keep the original wording. Ask just the first question and wait for me.",
              "只练范围内没做的题和需要重练的题。先报题数，保留题目原文。一次只出一道，等我作答。"],
             ["Use my practice bank and latest progress. Count remaining and retry items. Keep the original wording and wait after each question.",
              "根据我的题库和最新进度，只练未做和需要重练的题。先报题数，保留原文，一次一道，等我答完。"],
             ["Pause here. Give me a checkpoint for a new chat with the remaining original questions, shared facts, order and coaching language. Separate unchecked, assisted and independent work. If the old sheet won't be available, add enough to identify completed items too. No answers.",
              "先停一下，给新对话留份进度。带上剩余原题、共同条件、顺序和讲解语言。区分未判对错、靠提示完成和独立做对。旧卷带不过去时，已完成的题也简记条件和所求。别附答案。"]),
        case("group-project-review", ["Check team duties", "小组分工与互评"], ["team-handoff.md"],
             ["I am A. What do I still owe? Separate confirmed submissions, unverified versions and optional changes.",
              "我是 A，还需要交什么？区分已确认的回执、没核实的版本和可选建议。"],
             ["Compare my responsibilities with the team brief and receipts. What is still mine to submit or verify?",
              "对照小组要求、我负责的部分和已有回执，核查我本人还需要交什么、确认什么。"],
             ["Make a short private checklist with one owner per action. Leave out peer comments.",
              "整理成我自己核对用的清单，每项写明由谁确认，不要附上互评原文。"]),
        case("presentation-coach", ["Time a presentation", "汇报排练"], ["rehearsal.json"],
             ["Can the selected clips fit the time limit? Keep the introduction and handoff. How much time remains for the other required parts?",
              "已选片段能按时讲完吗？保留开头和交接，其他必讲内容还剩多少时间？"],
             ["Review my speaking section against my time limit. Propose the smallest cut that preserves the main result, limitation and handoff.",
              "核对我负责的部分和时间限制，尽量少改，保留主要结果、限制条件和交接。"],
             ["What still needs a timed read or the actual recording before I can decide where to cut?",
              "哪些结论要重新计时或听过录音才能确定？"]),
        case("audit-submission", ["Review the final ZIP", "提交包核查"], ["brief.md", "submission.zip"],
             ["Review the supplied ZIP contents against the brief. Which paths and report claims need fixing? Cite the evidence.",
              "对照作业要求检查提供的包内文本清单。哪些文件路径和报告说法需要修改？列出依据。"],
             ["Review my final ZIP against the latest instructions. Start with submission blockers and cite paths. Leave the originals intact.",
              "对照最新作业要求检查最终提交包。先列会影响提交的问题，给出证据路径，不改原件。"],
             ["Give me a checklist for the rebuilt ZIP. Keep unverified claims separate from confirmed errors.",
              "列出重新打包后要复查的项目，区分已确认的错误和还缺证据的说法。"]),
        case("paper-reproduce", ["Verify a result", "复现实验"], ["reproduction/report.md", "reproduction/saved.json", "reproduction/fit.py"],
             ["Inspect Table 1 against the saved result and source. Trace the tiny example by hand. Do not execute code. What does the evidence establish?",
              "对照旧记录和代码检查表 1。只阅读并手算这份小样例，不要执行代码。哪些结论有证据支持？"],
             ["Inspect the reported result and the supplied implementation. Explain which claims I can verify without a rerun and what a clean rerun would require. Do not run code yet.",
              "先静态核查报告结论和实现。哪些可以直接验证？要从头复现还缺什么？先不要执行。"],
             ["Which version, split and metric should a fresh result record so it can be compared fairly?",
              "新结果需要记录哪些版本、数据划分和指标信息才方便核对？"]),
    ]


def render():
    items = catalog()
    if sorted(i["id"] for i in items) != sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")):
        raise ValueError("Every published skill needs one starter")
    # Keep embedded course text inert even when a sample contains an HTML closing tag.
    data = json.dumps(items, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    banner = read(ROOT / "docs/course-skills.svg")
    elephant = banner.split("<!-- Reading elephant -->", 1)[1].rsplit("</g>", 1)[0].strip()
    return (read(HERE / "template.html").replace("<!--MASCOT-->", elephant)
            .replace("<!--LICENSE-->", "<!--\n" + read(ROOT / "LICENSE") + "\n-->")
            .replace("<!--CATALOG-->", data) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="detect stale examples without changing files")
    result = render()
    if parser.parse_args().check:
        if OUTPUT.read_text(encoding="utf-8") != result:
            raise SystemExit("Run python tools/starter/build.py to refresh Course-Skills.html")
    else:
        OUTPUT.write_bytes(result.encode("utf-8"))
