"""Reproduce the bundled examples. No AI client or external service needed."""
import argparse
import json
from pathlib import Path
import shutil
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

    package = EX / "submission.zip"
    print(t("\n02  Does the ZIP match the brief?", "\n02  最终 ZIP 符合作业要求吗？"))
    required = ["report.md", "README.md", "results/A.csv", "results/B.csv"]
    flags = [token for path in required for token in ("--require", path)]
    result = inspect("audit-submission/scripts/inventory.py", package, *flags)
    for issue in ("missing", "empty", "duplicates", "unverified"):
        for path in result[issue]:
            category = {"missing":"缺失", "empty":"空文件", "duplicates":"重名", "unverified":"待验证"}[issue]
            print(f"  {t(issue, category)}   {path}")
            for match in result["possible_matches"].get(path, []):
                print("  " + t("found at", "实际位置") + "  " + match)

    print(t("\n03  Does B really beat A by 5 points?", "\n03  B 真的领先 5 个百分点吗？"))
    node = shutil.which("node")
    if not node:
        print(t("  Skipped comparison. Node.js 18.3+ is required.", "  未比较预测结果。此步需要 Node.js 18.3 或更高版本。"))
        return 2
    with ZipFile(package) as archive, TemporaryDirectory() as tmp:
        paths = []
        for key in ("A", "B"):
            member = f"results/{key}.csv"
            if any(member in result[k] for k in ("missing", "empty", "duplicates", "unverified")):
                raise SystemExit("Missing or ambiguous example data.")
            csv = Path(tmp) / (key + ".csv")
            csv.write_bytes(archive.read(member))
            paths.append(str(csv))
        job = subprocess.run([node, str(SKILLS / "compare-eval-runs/scripts/compare.js"), *paths, "--lang", lang],
                             capture_output=True, encoding="utf-8")
        if job.returncode:
            raise SystemExit(job.stderr or "Could not compare the demo files.")
        print(job.stdout.strip())
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("en", "zh"), default="en")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(demo(parser.parse_args().lang))
