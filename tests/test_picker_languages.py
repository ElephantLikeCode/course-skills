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
    el("lang").value=ui;
    el("lang").dispatchEvent(new Event("change"));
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
  el("lang").value=el("lang").value==="zh"?"en":"zh";
  el("lang").dispatchEvent(new Event("change"));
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
    el("lang").value=ui;
    el("lang").dispatchEvent(new Event("change"));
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
  el("lang").value=el("lang").value==="zh"?"en":"zh";
  el("lang").dispatchEvent(new Event("change"));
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


# All exercises use public fixtures. No real clipboard, uploads or user files.
ACTIONS = r"""
<script>
try {
  const el = id => document.getElementById(id);
  const rows = JSON.parse(el("data").textContent);
  const labels = JSON.parse(el("strings").textContent);
  let copied;
  Object.defineProperty(navigator,"clipboard",{value:{writeText:s=>{copied=s}}});
  const check = (condition, message) => { if (!condition) throw Error(message); };
  const select = (id,value) => {
    el(id).value=value;
    check(el(id).value===String(value),id+" option not found: "+value);
    el(id).dispatchEvent(new Event("change"));
  };
  const setText = (id,value) => {el(id).value=value;el(id).dispatchEvent(new Event("input"));};
  const task = name => select("choice",rows.findIndex(r=>r.id===name));
  const click = id => el(id).click();
  const read = button => {
    copied=null;click(button);
    check(copied && copied===el(button==="copy"?"full":"follow").textContent,"bad copy: "+button);
    return copied;
  };
  const prompt = () => read("copy");
  const follow = () => read("again");
  /* RUN */
  document.body.textContent="PASS";
} catch (e) { document.body.textContent="FAIL "+e.message; }
</script>
"""

LANGUAGES = r"""
  const languages=["en","zh","es","ja"];
  for (const [index,ui] of languages.entries()) {
    select("lang",ui);
    check(document.documentElement.lang.split("-")[0]===ui,"interface");
    for (const row of rows) {
      task(row.id);
      check(el("title").textContent===row.label[index],row.id+" label");
      check(el("edit").value===row.ask[index],row.id+" request");
      check(el("result").textContent.length>25 && !el("sampleTools").hidden,"example missing");
      // Isolate the study language from both interface and original material.
      for (const from of row.zhMaterials && Object.keys(row.zhMaterials).length ? languages : ["en"]) {
        select("sourceLang",from);
        const originals=from==="en"?row.materials:row[from+"Materials"];
        for (const code of languages) {
          select("coach",code);
          for (const mode of ["chat","installed"]) {
            click(mode);
            const start=prompt(), next=follow(), name=labels[ui].languages[code];
            check(start.includes(name)&&next.includes(name),row.id+" coaching "+code);
            check(start.includes(row.guide)===(mode==="chat"),"wrong skill content");
            check(start.includes("$"+row.id)===(mode==="installed"),"wrong skill ID");
            check(start.endsWith(row.ask[index]),"request changed");
            check(Object.values(originals).every(s=>start.includes(s)),row.id+" source "+from);
            check(!start.includes(row.outcome[index]),"example leaked to clipboard");
          }
        }
      }
      click("own");
      check(el("sampleTools").hidden&&el("result").textContent==="","sample visible");
      for(const mode of ["chat","installed"]){
        click(mode);
        check(prompt().endsWith(row.own[index]),"own materials");
        if(!el("action").hidden)for(const opt of el("action").options){
          select("action",opt.value);
          const action=row.options[Number(opt.value)];
          check(follow().includes(action.text[index]),"follow-up lost");
          check(!action.local||mode==="installed","local action exposed to regular chat");
        }
      }
      click("sample");click("chat");select("coach","auto");select("sourceLang","en");
    }
  }
"""

PROGRESS = r"""
  const note="Private week 7, Q2(ii) <em>text</em> & notes";
  const extra="My own question? /not-a-link/#55";
  task("study-session"); click("own");
  check(!el("resume").hidden&&!el("include").checked,"progress should be optional");
  click("include");
  check(el("copy").disabled&&el("save").disabled,"empty checkpoint");
  setText("progress",note);setText("edit",extra);
  check(prompt().includes(note)&&prompt().endsWith(extra)&&!el("full").querySelector("em"),"note not literal");
  check(!follow().includes(note)&&!location.href.includes("Private"),"follow-up or URL disclosed note");
  select("lang","ja");
  check(prompt().includes(note)&&prompt().endsWith(extra),"switch lost work");
  check(prompt().includes(labels.ja.ui.resumeAuto),"wrong default on resume");
  click("include");
  check(!prompt().includes(note)&&!el("full").textContent.includes(note),"unchecked note leaked");
  click("include");
  check(prompt().includes(note),"lost draft after unticking");
  task("exam-simulator");
  check(!el("include").checked&&!prompt().includes(note),"progress crossed tasks");
  click("include");setText("progress","Q1 pending");click("installed");
  check(prompt().includes("Q1 pending")&&!prompt().includes(note),"course confusion");
  click("reset");
  check(!prompt().includes("Q1 pending")&&!el("include").checked,"reset retained note");
  task("study-session");click("include");click("sample");
  check(!prompt().includes(note)&&!prompt().includes(extra)&&el("resume").hidden,"sample received draft");
  setText("edit","sensitive content");select("coach","other");
  check(el("copy").disabled&&el("save").disabled&&el("again").disabled,"empty language");
  setText("customCoach","Kiswahili");
  check(prompt().includes("Kiswahili")&&follow().includes("Kiswahili"),"custom coaching");
  click("share");
  check(copied==="https://skills.100elephants.top/?lang=ja#study-session","unsafe link: "+copied);
  click("own");
  check(!el("include").checked&&!prompt().includes(note),"implicit note on return");
  click("include");click("reset");click("include");
  check(!el("progress").value,"reset must remove draft");
  task("lecture-translator");
  check(el("resume").hidden&&el("progress").value==="","wrong resume task");
  select("target","other");setText("customTarget","Malay");
  for(const text of [prompt(),follow()])check(text.includes("Kiswahili")&&text.includes("Malay"),"target/coach");
  select("lang","es");select("coach","zh-Hant");
  check(prompt().includes("chino tradicional")&&follow().includes("Malay"),"explicit setting lost");
  task("exam-lookup");
  check(!el("resume").hidden&&!prompt().includes("Malay"),"target leaked or notes unavailable");
"""

PRACTICE = r"""
  task("exam-simulator");
  for(const ui of ["en","zh","ja","es"]){
    select("lang",ui);
    for(const source of ["en","zh","ja","es"]){
      select("sourceLang",source);
      const practice=rows.find(r=>r.id==="exam-simulator");
      const bank=(source==="en"?practice.materials:practice[source+"Materials"])["practice.md"];
      const stem=id=>bank.split("\n").find(line=>line.startsWith("| "+id+" |")).split("|")[4].trim();
      for(const mode of ["chat","installed"]){
        click(mode);click("drill");
        const single=prompt(), dict=labels[ui].ui;
        check(el("result").textContent.includes(stem("A2"))&&!el("result").textContent.includes(stem("S1")),"drill leaked");
        click("paper");
        const paper=prompt();
        check(paper.includes(dict.paperRule)&&paper.endsWith(dict.paperRequest),"missing questions-only instruction");
        check(!paper.includes(dict.packetRequest)&&!paper.includes(dict.answer),"key in test prompt");
        const preview=el("result").textContent;
        check(preview.includes(stem("A2"))&&preview.includes(stem("S1"))&&!preview.includes("17")&&!preview.includes("1/16"),"wrong self-test");
        check(!Array.from(el("action").options).some(o=>practice.options[o.value].id==="answers"),"answer request offered");
        click("packet");
        check(prompt().includes(dict.packetRule)&&prompt().endsWith(dict.packetRequest),"packet lost");
        check(el("result").textContent.includes(dict.answer)&&!prompt().includes(dict.answer),"sample key missing or copied");
        click("drill");
        check(prompt()===single&&!el("result").textContent.includes(dict.answer),"key carried back to drill");
      }
    }
  }
  click("paper");setText("edit","custom paper");click("packet");setText("edit","key draft");
  click("drill");check(!prompt().includes("custom paper")&&!prompt().includes("key draft"),"draft leaked");
  click("paper");check(prompt().endsWith("custom paper"),"lost paper draft");
"""

SAVE_AND_COPY = r"""
  // Observe the actual payload sent to the download link, without writing user files.
  let saved, filename;
  const RealBlob=window.Blob;
  window.Blob=class extends RealBlob {
    constructor(parts,options){super(parts,options);saved=parts.join("");}
  };
  HTMLAnchorElement.prototype.click=function(){filename=this.download;};
  const saveCheck=()=>{
    saved=null;click("save");
    check(saved===prompt()+"\n","download differs from copied text");
    check(filename==="study-session-zh.md","wrong download name");
  };
  saveCheck();
  click("own");click("include");setText("progress","Week 6: Q2 still open");
  saveCheck();check(saved.includes("Week 6"),"opted-in note missing");
  click("include");saveCheck();check(!saved.includes("Week 6"),"unchecked note saved");
  click("sample");
  navigator.clipboard.writeText=()=>{throw Error("offline clipboard unavailable");};
  click("copy");
  check(el("panel").open&&window.getSelection().toString()===el("full").innerText,"manual copy failed");
  click("share");
  check(!el("shareUrl").hidden&&el("shareUrl").value==="https://skills.100elephants.top/?lang=zh#study-session","manual link failed");
"""

@unittest.skipUnless(CHROME, "Set CHROME_PATH to run the browser check.")
class PickerLanguages(unittest.TestCase):
    def test_copied_sources_and_followup_language(self):
        self.run_picker(CHECK)

    def test_shared_tasks_and_draft_privacy(self):
        self.run_picker(NAVIGATION, "#audit-submission")

    def test_first_visit_and_practice_formats(self):
        self.run_picker(FIRST_VISIT, "?lang=zh")

    def test_four_language_prompts_and_examples(self):
        self.run_picker(ACTIONS.replace("/* RUN */", LANGUAGES), "?lang=es")

    def test_pasted_progress_and_share_privacy(self):
        self.run_picker(ACTIONS.replace("/* RUN */", PROGRESS), "?lang=en&discard=private")

    def test_full_set_without_answers(self):
        self.run_picker(ACTIONS.replace("/* RUN */", PRACTICE), "?lang=ja#exam-simulator")

    def test_saved_markdown_matches_copy_and_fallback(self):
        self.run_picker(ACTIONS.replace("/* RUN */", SAVE_AND_COPY), "?lang=zh")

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
