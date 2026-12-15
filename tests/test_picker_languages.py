"""Run the offline picker with an isolated Chrome profile and an in-memory clipboard."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("CHROME_PATH") or next(
    (path for name in ("google-chrome", "chromium", "chromium-browser", "chrome")
     if (path := shutil.which(name))), None)
if not CHROME and os.name == "nt":
    browser = Path(os.environ.get("ProgramFiles", "")) / "Google/Chrome/Application/chrome.exe"
    if browser.is_file():
        CHROME = str(browser)

# Run against a temporary copy. Drive real controls and capture the clipboard payload in memory.
CHECK = r"""
<script>
try {
  const el = id => document.getElementById(id);
  const select = (id, value) => {
    el(id).value = value;
    el(id).dispatchEvent(new Event("change"));
  };
  const rows = JSON.parse(el("data").textContent);
  const practice = rows.find(row => row.id === "exam-simulator");
  let copied;
  Object.defineProperty(navigator, "clipboard", {value:{writeText: s => {copied = s}}});
  const capture = (button, preview) => {
    copied = null;
    el(button).click();
    if (!copied || copied !== el(preview).textContent) throw Error(button + " differs from preview");
    return copied;
  };
  const translator = rows.findIndex(row => row.id === "lecture-translator");
  for (const ui of ["en", "zh"]) {
    if (!document.documentElement.lang.startsWith(ui)) el("lang").click();
    for (const mode of ["chat", "installed"]) {
      el(mode).click();
      select("choice", String(translator));
      select("target", "en");
      select("coach", "zh");
      for (const msg of [capture("copy", "full"), capture("again", "follow")]) {
        if (!msg.includes(ui === "en" ? "Translate into English" : "译为英语") ||
            !msg.includes(ui === "en" ? "Simplified Chinese" : "简体中文"))
          throw Error("lost the independent translation or explanation language");
      }
      select("target", "other");
      el("customTarget").value = "Italian";
      el("customTarget").dispatchEvent(new Event("input"));
      if (!capture("again", "follow").includes("Italian")) throw Error("lost custom target");
      select("choice", String(rows.indexOf(practice)));
      if (capture("again", "follow").includes("Italian")) throw Error("target leaked to practice");
      for (const [source, coach] of [["en","en"], ["en","zh"], ["zh","zh"]]) {
        select("sourceLang", source);
        select("coach", coach);
        const name = el("coach").selectedOptions[0].text;
        const prompt = capture("copy", "full");
        const sample = (source === "en" ? practice.materials : practice.zhMaterials)["practice.md"];
        if (!prompt.includes(sample) || !prompt.includes(name)) throw Error(source + "/" + coach);
        el("packet").click();
        const packet = capture("copy", "full");
        const cue = ui === "en" ? "Use Packet mode" : "整套出题（Packet）";
        if (!packet.includes(cue) || !packet.includes(sample) || !packet.includes(name) ||
            !packet.endsWith(el("edit").value)) throw Error("packet instructions or source missing");
        el("drill").click();
        if (capture("copy", "full") !== prompt || prompt.includes(cue)) throw Error("packet leaked to drill");
        if (ui === "en" && coach === "en" && /[\u3400-\u9fff]/.test(prompt)) throw Error("unexpected Chinese");
      }
      // A learner can change the explanation language between messages.
      el("own").click();
      for (const task of Array.from(el("choice").options)) {
        select("choice", task.value);
        const options = el("action").hidden ? [null] : Array.from(el("action").options);
        for (const option of options) {
          if (option) select("action", option.value);
          for (const code of ["en", "zh"]) {
            select("coach", code);
            const name = el("coach").selectedOptions[0].text;
            if (!capture("again", "follow").includes(name)) throw Error(task.text+" lost "+name);
          }
          select("coach", "auto");
          const auto = capture("again", "follow");
          if (!auto.includes(ui === "en" ? "current language" : "沿用")) throw Error(task.text+" lost Auto");
        }
      }
      el("sample").click();
    }
  }
  document.body.textContent = "PASS";
} catch (e) { document.body.textContent = "FAIL " + e.message; }
</script>
"""

NAVIGATION = r"""
<script>
try {
  const el = id => document.getElementById(id);
  const rows = JSON.parse(el("data").textContent);
  const indexOf = task => rows.findIndex(row => row.id === task);
  const verify = (task, fragment = "#" + task) => {
    const index = indexOf(task);
    if (location.hash !== fragment || el("id").textContent !== "$" + task ||
        el("choice").selectedIndex !== index ||
        el("list").querySelectorAll("button")[index].getAttribute("aria-current") !== "true")
      throw Error("expected " + task + ", got " + el("id").textContent + " at " + location.hash);
  };
  verify("audit-submission");
  el("edit").value = "private draft";
  el("edit").dispatchEvent(new Event("input"));
  el("list").querySelectorAll("button")[indexOf("presentation-coach")].click();
  verify("presentation-coach");
  el("lang").click();
  verify("presentation-coach");
  el("choice").value = String(indexOf("audit-submission"));
  el("choice").dispatchEvent(new Event("change"));
  verify("audit-submission");
  if (el("edit").value !== "private draft") throw Error("draft lost");
  for (const hash of ["#study-session", "#unknown", ""]) {
    location.hash = hash;
    window.dispatchEvent(new Event("hashchange"));
    verify("study-session", hash);
  }
  document.body.textContent = "PASS";
} catch (e) { document.body.textContent = "FAIL " + e.message; }
</script>
"""


FIRST_VISIT = r"""
<script>
try {
  const el = id => document.getElementById(id);
  const rows = JSON.parse(el("data").textContent);
  let copied;
  Object.defineProperty(navigator, "clipboard", {value:{writeText: text => {copied = text}}});
  function check(ok, why) { if (!ok) throw Error(why); }
  function capture() {
    copied = null;
    el("copy").click();
    check(copied && copied === el("full").textContent, "clipboard and preview differ");
    return copied;
  }
  check(document.documentElement.lang === "zh-CN", "explicit language ignored");
  check(el("id").textContent === "$study-session" && el("id").hidden, "wrong default task");
  check(el("format").hidden && el("chat").getAttribute("aria-pressed") === "true", "wrong initial mode");
  for (const ui of ["zh", "en"]) {
    if (!document.documentElement.lang.startsWith(ui)) el("lang").click();
    for (const [i,row] of rows.entries()) {
      el("list").querySelectorAll("button")[i].click();
      check(el("title").textContent === row.label[Number(ui === "zh")], row.id + " label");
      check(el("example").textContent.trim().length > 5, row.id + " help text");
      check(el("format").hidden === (row.id !== "exam-simulator"), "format shown for wrong task");
      for (const own of [false, true]) {
        el(own ? "own" : "sample").click();
        for (const installed of [false,true]) {
          el(installed ? "installed" : "chat").click();
          const text = capture();
          check(el("id").hidden !== installed, "skill name visibility");
          check(installed === text.includes("$" + row.id), "wrong invocation");
          check(installed !== text.includes(row.guide), "wrong guide");
          check(text.endsWith(el("edit").value), "request mismatch");
          for (const file of Object.values(row.materials)) check(text.includes(file) !== own, "sample leaked or missing");
          if (ui === "en") check(!/[\u3400-\u9fff]/.test(text), "unexpected Chinese");
        }
      }
      el("chat").click();
      el("sample").click();
    }
  }
  el("list").querySelectorAll("button")[rows.findIndex(r=>r.id==="exam-simulator")].click();
  const start = el("edit").value;
  el("packet").click();
  check(capture().includes("at once") && !capture().includes(start), "drill leaked into full set");
  el("edit").value = "My draft";
  el("edit").dispatchEvent(new Event("input"));
  el("drill").click();
  check(el("edit").value===start,"drill draft lost");
  el("packet").click();
  check(el("edit").value==="My draft","full set draft lost");
  el("own").click();
  check(!capture().includes("My draft"),"sample draft leaked");
  el("lang").click();
  check(capture().includes("一次列出")&&!capture().includes("一次一道"),"packet not translated");
  el("drill").click();
  check(capture().includes("一次一道"),"missing drill");
  el("packet").click();
  el("sample").click();
  check(el("edit").value==="My draft","draft erased by UI switch");
  el("reset").click();
  check(el("edit").value.includes("一次列出"),"reset chose the wrong format");
  document.body.textContent="PASS";
} catch (e) { document.body.textContent="FAIL " + e.message; }
</script>
"""


@unittest.skipUnless(CHROME, "Set CHROME_PATH to run the browser check.")
class PickerLanguages(unittest.TestCase):
    def test_copied_sources_and_followup_language(self):
        self.run_picker(CHECK)

    def test_shared_tasks_and_draft_privacy(self):
        self.run_picker(NAVIGATION, "#audit-submission")

    def test_first_visit_and_practice_formats(self):
        self.run_picker(FIRST_VISIT, "?lang=zh")

    def run_picker(self, script, fragment=""):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "picker.html"
            source = (ROOT / "Course-Skills.html").read_text(encoding="utf-8")
            page.write_text(source.replace("</body>", script + "</body>"), encoding="utf-8")
            result = subprocess.run(
                [CHROME, "--headless", "--no-first-run", "--disable-background-networking",
                 "--disable-sync", f"--user-data-dir={Path(tmp) / 'profile'}", "--dump-dom", page.as_uri() + fragment],
                capture_output=True, timeout=60, check=True, encoding="utf-8", errors="replace")
            body = result.stdout.rsplit("<body>", 1)[-1].split("</body>", 1)[0][-300:]
            self.assertEqual(body.strip(), "PASS")


if __name__ == "__main__":
    unittest.main()
