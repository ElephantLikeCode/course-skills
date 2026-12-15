"""Reproduce the bundled examples. No AI client or external service needed."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
EX = ROOT / "examples"
SKILLS = ROOT / "skills"


def inspect(script, *args):
    job = subprocess.run([sys.executable, str(SKILLS / script), *map(str, args)],
                         capture_output=True, encoding="utf-8")
    # 1 is a successful check with unresolved findings.
    if job.returncode not in (0, 1) or not job.stdout:
        raise SystemExit(job.stderr or "Check failed.")
    return json.loads(job.stdout)


def demo(lang):
    def t(en, zh):
        return zh if lang == "zh" else en

    print(t("Course Skills / Synthetic examples", "Course Skills / 合成示例"))
    print(t("\n01  Where did we stop?", "\n01  下次从哪一页继续？"))
    review = inspect("lecture-coverage/scripts/pages.py", "check", EX / "review.json")
    for task in review["unresolved"]:
        status = t("No destination recorded", "未记录笔记位置") if task["status"] == "gap" else t("Unresolved", "待核实")
        pages = str(task["first"])
        if task["first"] != task["last"]:
            pages += "-" + str(task["last"])
        print(f"  {task['source']} / p.{pages}   {status}")

    for question in review["questions"]:
        label = t("Student question (original)", "仍有疑问（原文）")
        print(f"  {question['source']} / p.{question['page']}   {label}   {question['question']}")

    package = EX / "submission.zip"
    print(t("\n02  Does the ZIP match the brief?", "\n02  最终 ZIP 符合作业要求吗？"))
    required = ["report.md", "README.md", "rehearsal.json"]
    flags = [token for path in required for token in ("--require", path)]
    result = inspect("audit-submission/scripts/inventory.py", package, *flags)
    for issue in ("missing", "empty", "duplicates", "unverified"):
        for path in result[issue]:
            category = {"missing":"缺失", "empty":"空文件", "duplicates":"重名", "unverified":"待验证"}[issue]
            print(f"  {t(issue, category)}   {path}")
            for match in result["possible_matches"].get(path, []):
                print("  " + t("found at", "实际位置") + "  " + match)

    print(t("\n03  Does the presentation fit?", "\n03  汇报能在限时内讲完吗？"))
    member = "rehearsal.json"
    if any(member in result[k] for k in ("missing", "empty", "duplicates", "unverified")):
        raise SystemExit("The rehearsal plan is missing or ambiguous.")
    with ZipFile(package) as archive, TemporaryDirectory() as tmp:
        plan = Path(tmp) / member
        plan.write_bytes(archive.read(member))
        timing = inspect("presentation-coach/scripts/timing.py", plan)

    selected = timing["selected_ms"] / 1000
    budget = timing["budget_ms"] / 1000
    balance = timing["balance_ms"] / 1000
    status = t("Over by", "超时") if balance < 0 else t("Time left", "剩余")
    print(f"  {t('Selected', '已选片段')}   {selected:g} s / {budget:g} s")
    print(f"  {status}   {abs(balance):g} s")
    missing = ", ".join(timing["missing"]) or t("none", "无")
    print(f"  {t('Missing clip', '缺少片段')}   {missing}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("en", "zh"), default="en")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(demo(parser.parse_args().lang))
