import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Typing Practice", page_icon="⌨️", layout="wide")

if "stage" not in st.session_state:
    st.session_state.stage = "input"
if "text" not in st.session_state:
    st.session_state.text = ""
if "raw" not in st.session_state:
    st.session_state.raw = ""

TYPING_HTML = """
<style>
  * { box-sizing: border-box; }
  html, body { height: 100%; margin: 0; }
  body {
    background: #18191b;
    color: #d8dade;
    display: flex;
    flex-direction: column;
    font-family: ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, "Liberation Mono", monospace;
    overflow: hidden;
  }
  .stats {
    display: flex;
    border-bottom: 1px solid #2c2f34;
    background: #1d1f22;
    flex: 0 0 auto;
  }
  .stat { padding: 8px 24px; border-right: 1px solid #2c2f34; min-width: 110px; }
  .stat .l { font-size: 11px; color: #8c9199; text-transform: uppercase; letter-spacing: 0.06em; }
  .stat .v { font-size: 22px; font-weight: 600; color: #f0f2f5; margin-top: 2px; }

  .wrap {
    flex: 1 1 auto;
    min-height: 0;
    width: 100%;
    max-width: 980px;
    margin: 0 auto;
    padding: 16px 24px 24px;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
  .row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    flex: 0 0 auto;
  }
  .row .btns { display: flex; gap: 8px; }
  #status { font-size: 13px; color: #e5b828; }

  .stage {
    position: relative;
    background: #25272a;
    border: 1px solid #32353b;
    border-radius: 14px;
    padding: 26px 32px 30px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    cursor: text;
  }
  .stage.paused { opacity: 0.72; }

  .top-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 10px;
  }
  .progress {
    font-size: 24px;
    font-weight: 600;
    color: #e5b828;
    letter-spacing: 0.03em;
    line-height: 1.1;
  }
  .ret-glyph {
    font-size: 18px;
    color: #5c6066;
    margin-top: 6px;
    margin-bottom: 10px;
    user-select: none;
  }

  .text {
    position: relative;
    height: 156px; /* ~3 lines at 30px * 1.72 */
    overflow-y: hidden;
    font-size: 30px;
    line-height: 1.72;
    color: #5d6168;
    white-space: pre-wrap;
    word-break: break-word;
    letter-spacing: 0.01em;
    user-select: none;
  }
  .ok { color: #dcdfe4; }
  .bad {
    color: #ff5c6c;
    border-bottom: 2px solid #e05260;
    padding-bottom: 1px;
  }
  .word-err {
    border-bottom: 2px solid rgba(224, 82, 96, 0.75);
    padding-bottom: 1px;
  }
  .cur {
    position: relative;
    color: #8f949c;
  }
  .cur::before {
    content: "";
    position: absolute;
    left: -1px;
    top: 4px;
    bottom: 2px;
    width: 2.5px;
    background: #eab308;
    border-radius: 2px;
    animation: blink 1.05s steps(1, end) infinite;
  }
  @keyframes blink {
    0%, 49% { opacity: 1; }
    50%, 100% { opacity: 0.15; }
  }
  .nl-badge {
    font-size: 18px;
    color: #e5b828;
    opacity: 0.85;
    margin-right: 4px;
  }

  /* Invisible input keeps native keyboard/IME focus & backspace working */
  textarea#box {
    position: fixed;
    opacity: 0;
    pointer-events: none;
    width: 1px;
    height: 1px;
    left: -9999px;
  }

  .hint {
    font-size: 12px;
    color: #7c818a;
    margin-top: 12px;
    text-align: center;
  }
  button {
    background: #2d3035;
    color: #e2e5e9;
    border: 1px solid #3c4047;
    padding: 7px 14px;
    border-radius: 8px;
    cursor: pointer;
    font-size: 13px;
    font-family: inherit;
  }
  button:hover { background: #383c42; }
  #done {
    display: none;
    margin-top: 14px;
    padding: 12px 16px;
    border-radius: 10px;
    background: #1d2d22;
    border: 1px solid #2e5238;
    color: #9be79b;
    font-size: 14px;
  }
</style>

<div class="stats">
  <div class="stat"><div class="l">Speed (WPM)</div><div class="v" id="wpm">–</div></div>
  <div class="stat"><div class="l">Accuracy</div><div class="v" id="acc">–</div></div>
  <div class="stat"><div class="l">Time</div><div class="v" id="time">0:00</div></div>
  <div class="stat"><div class="l">Words</div><div class="v" id="words">0</div></div>
</div>

<div class="wrap">
  <div class="row">
    <span id="status">Click the text area and start typing</span>
    <div class="btns">
      <button id="pause" type="button">⏸ Pause</button>
      <button id="reset" type="button">⟲ Reset</button>
    </div>
  </div>

  <div class="stage" id="stage">
    <div class="top-meta">
      <div class="progress" id="progress">0/0</div>
    </div>
    <div class="ret-glyph" title="Newline indicator">↵</div>
    <div class="text" id="text"></div>
    <div class="hint">Click anywhere on the card to focus. Clock starts on first keystroke · Backspace fixes mistakes · Pause and type to resume.</div>
  </div>

  <textarea id="box" autofocus spellcheck="false" autocomplete="off"
            autocapitalize="off" autocorrect="off"></textarea>
  <div id="done"></div>
</div>

<script>
const TARGET = __TEXT__;
const disp = document.getElementById("text");
const stage = document.getElementById("stage");
const ta = document.getElementById("box");
const $ = id => document.getElementById(id);

let start = null, timer = null, finished = false;
let paused = false, pausedAt = null;
let totalKeys = 0, correctKeys = 0, prevLen = 0;

function esc(c) {
  return c === "<" ? "&lt;" : c === ">" ? "&gt;" : c === "&" ? "&amp;" : c;
}

function getErrorWords(v) {
  // Underline words that contain at least one typed mistake so far
  const badRanges = [];
  let i = 0;
  while (i < TARGET.length) {
    if (TARGET[i] === " " || TARGET[i] === "\\n") { i++; continue; }
    const startIdx = i;
    let hasErr = false;
    while (i < TARGET.length && TARGET[i] !== " " && TARGET[i] !== "\\n") {
      if (i < v.length && v[i] !== TARGET[i]) hasErr = true;
      i++;
    }
    if (hasErr) badRanges.push([startIdx, i]);
  }
  return badRanges;
}

function isInErrorWord(idx, ranges) {
  for (const [s, e] of ranges) {
    if (idx >= s && idx < e) return true;
  }
  return false;
}

function render() {
  const v = ta.value;
  const errWords = getErrorWords(v);
  let html = "";

  for (let i = 0; i < TARGET.length; i++) {
    const c = TARGET[i];
    const isCur = (i === v.length && !finished);
    let cls = [];

    if (i < v.length) {
      if (v[i] === c) {
        cls.push("ok");
        if (isInErrorWord(i, errWords)) cls.push("word-err");
      } else {
        cls.push("bad");
      }
    }
    if (isCur) cls.push("cur");

    let out = c === "\\n" ? '<span class="nl-badge">↵</span>\\n' : esc(c);
    if (cls.length) {
      html += `<span class="${cls.join(" ")}">${out}</span>`;
    } else {
      html += out;
    }
  }

  disp.innerHTML = html;
  $("progress").textContent = `${v.length}/${TARGET.length}`;

  const t = v.trim();
  $("words").textContent = t ? t.split(/\\s+/).length : 0;

  const cur = disp.querySelector(".cur");
  if (cur) {
    const desiredTop = cur.offsetTop - disp.clientHeight * 0.35;
    disp.scrollTop = Math.max(0, desiredTop);
  }
}

function fmt(s) {
  s = Math.floor(s);
  return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
}

function stats() {
  if (!start) return;
  const now = paused ? pausedAt : Date.now();
  const secs = (now - start) / 1000;
  const v = ta.value;
  let good = 0;
  for (let i = 0; i < v.length && i < TARGET.length; i++) {
    if (v[i] === TARGET[i]) good++;
  }
  const mins = Math.max(secs, 1) / 60;
  $("wpm").textContent = Math.round((good / 5) / mins);
  $("acc").textContent = (totalKeys ? Math.round(correctKeys / totalKeys * 100) : 100) + "%";
  $("time").textContent = fmt(secs);
}

function pauseNow() {
  if (!start || finished || paused) return;
  paused = true;
  pausedAt = Date.now();
  clearInterval(timer);
  stage.classList.add("paused");
  $("status").textContent = "⏸ Paused – start typing to continue";
  stats();
}

function resumeNow() {
  if (!paused) return;
  start += Date.now() - pausedAt;
  paused = false;
  pausedAt = null;
  stage.classList.remove("paused");
  timer = setInterval(stats, 200);
  $("status").textContent = "Typing...";
}

function finish() {
  finished = true;
  clearInterval(timer);
  stats();
  ta.disabled = true;
  $("status").textContent = "Completed";
  const d = $("done");
  d.style.display = "block";
  d.textContent = "Done! Speed: " + $("wpm").textContent + " WPM, accuracy: "
                  + $("acc").textContent + ", time: " + $("time").textContent + ".";
  render();
}

stage.addEventListener("click", () => {
  if (!finished) ta.focus();
});

ta.addEventListener("input", () => {
  if (finished) return;
  resumeNow();
  let v = ta.value;
  if (!start && v.length > 0) {
    start = Date.now();
    timer = setInterval(stats, 200);
  }
  if (v.length > TARGET.length) {
    v = v.slice(0, TARGET.length);
    ta.value = v;
  }
  if (v.length > prevLen) {
    for (let i = prevLen; i < v.length; i++) {
      totalKeys++;
      if (v[i] === TARGET[i]) correctKeys++;
    }
  }
  prevLen = v.length;
  render();
  stats();
  if (ta.value === TARGET) finish();
});

ta.addEventListener("paste", e => e.preventDefault());

$("pause").addEventListener("click", (e) => {
  e.stopPropagation();
  pauseNow();
  ta.focus();
});

$("reset").addEventListener("click", (e) => {
  e.stopPropagation();
  clearInterval(timer);
  start = null; finished = false; paused = false; pausedAt = null;
  totalKeys = 0; correctKeys = 0; prevLen = 0;
  ta.value = ""; ta.disabled = false;
  stage.classList.remove("paused");
  $("wpm").textContent = "–"; $("acc").textContent = "–"; $("time").textContent = "0:00";
  $("status").textContent = "Click the text area and start typing";
  $("done").style.display = "none";
  disp.scrollTop = 0;
  render();
  ta.focus();
});

render();
ta.focus();
</script>
"""


def clean_text(raw: str) -> str:
    raw = raw.replace("\r\n", "\n").replace("\r", "\n").replace("\t", "    ")
    lines = [ln.rstrip() for ln in raw.split("\n")]
    return "\n".join(lines).strip("\n")


def input_screen():
    st.title("⌨️ Typing Practice")
    st.write("Paste the text you want to practice with, then click **Practice**.")
    raw = st.text_area(
        "Your text",
        value=st.session_state.raw,
        height=250,
        placeholder="Paste your text here...",
    )
    if st.button("Practice", type="primary"):
        cleaned = clean_text(raw)
        if len(cleaned.strip()) < 5:
            st.warning("Please paste a bit more text (at least a few words).")
        else:
            st.session_state.raw = raw
            st.session_state.text = cleaned
            st.session_state.stage = "practice"
            st.rerun()


def practice_screen():
    if st.button("← Back to pad"):
        st.session_state.stage = "input"
        st.rerun()
    payload = json.dumps(st.session_state.text).replace("</", "<\\/")
    components.html(TYPING_HTML.replace("__TEXT__", payload), height=560, scrolling=False)


if st.session_state.stage == "input":
    input_screen()
else:
    practice_screen()
