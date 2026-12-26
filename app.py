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
  html, body { height:100%; margin:0; }
  body { background:#121212; color:#eee; display:flex; flex-direction:column;
         font-family: -apple-system, "Segoe UI", Roboto, sans-serif; overflow:hidden; }
  .stats { display:flex; border-bottom:1px solid #2a2a2a; flex:0 0 auto; }
  .stat { padding:8px 28px; border-right:1px solid #2a2a2a; min-width:110px; }
  .stat .l { font-size:12px; color:#999; }
  .stat .v { font-size:26px; font-weight:600; }
  .wrap { flex:1 1 auto; min-height:0; width:100%; max-width:860px; margin:0 auto;
          padding:12px 16px 16px; display:flex; flex-direction:column; }
  .row { display:flex; justify-content:space-between; align-items:center;
         margin-bottom:8px; flex:0 0 auto; }
  .row .btns { display:flex; gap:8px; }
  #status { font-size:13px; color:#f5c46b; }
  .text { position:relative; flex:1 1 55%; min-height:80px; overflow-y:auto;
          font-size:22px; line-height:1.9; color:#8a8a8a; white-space:pre-wrap;
          word-break:break-word; padding-right:8px; scroll-behavior:smooth; }
  .ok { color:#fff; }
  .bad { color:#ff6b6b; background:rgba(255,80,80,.25); border-radius:3px; }
  .cur { border-bottom:3px solid #fff; color:#ddd; }
  .hint { font-size:13px; color:#999; margin:10px 0 6px; flex:0 0 auto; }
  textarea { flex:1 1 35%; min-height:80px; width:100%; background:#141414;
             color:#fff; font-size:18px; padding:14px; border:2px solid #555;
             border-radius:16px; outline:none; resize:none; font-family:inherit;
             white-space:pre-wrap; overflow-y:auto; }
  textarea:focus { border-color:#fff; }
  textarea:disabled { opacity:.6; }
  button { background:#262626; color:#eee; border:none; padding:8px 16px;
           border-radius:10px; cursor:pointer; font-size:14px; }
  button:hover { background:#333; }
  #done { display:none; margin-top:8px; padding:10px 14px; border-radius:12px;
          background:#1d2b1d; color:#9be79b; font-size:15px; flex:0 0 auto; }
</style>

<div class="stats">
  <div class="stat"><div class="l">Speed (WPM)</div><div class="v" id="wpm">–</div></div>
  <div class="stat"><div class="l">Accuracy</div><div class="v" id="acc">–</div></div>
  <div class="stat"><div class="l">Time</div><div class="v" id="time">0:00</div></div>
  <div class="stat"><div class="l">Words</div><div class="v" id="words">0</div></div>
</div>

<div class="wrap">
  <div class="row">
    <span id="status"></span>
    <div class="btns">
      <button id="pause">⏸ Pause</button>
      <button id="reset">⟲ Reset</button>
    </div>
  </div>
  <div class="text" id="text"></div>
  <div class="hint">Type the text above. The clock starts with your first letter.
  Fix mistakes with backspace. Pause and just start typing again to continue.</div>
  <textarea id="box" autofocus spellcheck="false" autocomplete="off"
            autocapitalize="off" autocorrect="off"></textarea>
  <div id="done"></div>
</div>

<script>
const TARGET = __TEXT__;
const disp = document.getElementById("text");
const ta = document.getElementById("box");
const $ = id => document.getElementById(id);
let start = null, timer = null, finished = false;
let paused = false, pausedAt = null;
let totalKeys = 0, correctKeys = 0, prevLen = 0;

function esc(c){ return c==="<"?"&lt;":c===">"?"&gt;":c==="&"?"&amp;":c; }

function render(){
  const v = ta.value;
  let html = "";
  for (let i = 0; i < TARGET.length; i++) {
    const c = TARGET[i];
    let cls = "";
    if (i < v.length) cls = (v[i] === c) ? "ok" : "bad";
    else if (i === v.length && !finished) cls = "cur";
    let out = esc(c);
    if (c === "\\n" && (cls === "cur" || cls === "bad")) out = "↵\\n";
    html += cls ? `<span class="${cls}">${out}</span>` : out;
  }
  disp.innerHTML = html;
  const t = v.trim();
  $("words").textContent = t ? t.split(/\\s+/).length : 0;
  const cur = disp.querySelector(".cur");
  if (cur) {
    const target = cur.offsetTop - disp.clientHeight / 2;
    disp.scrollTop = Math.max(target, 0);
  }
  ta.scrollTop = ta.scrollHeight;
}

function fmt(s){
  s = Math.floor(s);
  return Math.floor(s/60) + ":" + String(s%60).padStart(2,"0");
}

function stats(){
  if (!start) return;
  const now = paused ? pausedAt : Date.now();
  const secs = (now - start) / 1000;
  const v = ta.value;
  let good = 0;
  for (let i = 0; i < v.length && i < TARGET.length; i++)
    if (v[i] === TARGET[i]) good++;
  const mins = Math.max(secs, 1) / 60;
  $("wpm").textContent = Math.round((good / 5) / mins);
  $("acc").textContent = (totalKeys ? Math.round(correctKeys / totalKeys * 100) : 100) + "%";
  $("time").textContent = fmt(secs);
}

function pauseNow(){
  if (!start || finished || paused) return;
  paused = true;
  pausedAt = Date.now();
  clearInterval(timer);
  $("status").textContent = "⏸ Paused – start typing to continue";
  stats();
}

function resumeNow(){
  if (!paused) return;
  start += Date.now() - pausedAt;
  paused = false;
  pausedAt = null;
  timer = setInterval(stats, 200);
  $("status").textContent = "";
}

function finish(){
  finished = true;
  clearInterval(timer);
  stats();
  ta.disabled = true;
  const d = $("done");
  d.style.display = "block";
  d.textContent = "Done! Speed: " + $("wpm").textContent + " WPM, accuracy: "
                  + $("acc").textContent + ", time: " + $("time").textContent + ".";
  render();
}

ta.addEventListener("input", () => {
  if (finished) return;
  resumeNow();
  let v = ta.value;
  if (!start && v.length > 0) {
    start = Date.now();
    timer = setInterval(stats, 200);
  }
  if (v.length > TARGET.length) { v = v.slice(0, TARGET.length); ta.value = v; }
  if (v.length > prevLen) {
    for (let i = prevLen; i < v.length; i++) {
      totalKeys++;
      if (v[i] === TARGET[i]) correctKeys++;
    }
  }
  prevLen = v.length;
  render(); stats();
  if (ta.value === TARGET) finish();
});

ta.addEventListener("paste", e => e.preventDefault());
$("pause").addEventListener("click", () => { pauseNow(); ta.focus(); });

$("reset").addEventListener("click", () => {
  clearInterval(timer);
  start = null; finished = false; paused = false; pausedAt = null;
  totalKeys = 0; correctKeys = 0; prevLen = 0;
  ta.value = ""; ta.disabled = false;
  $("wpm").textContent = "–"; $("acc").textContent = "–"; $("time").textContent = "0:00";
  $("status").textContent = "";
  $("done").style.display = "none";
  disp.scrollTop = 0;
  render(); ta.focus();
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
    raw = st.text_area("Your text", value=st.session_state.raw, height=250,
                       placeholder="Paste your text here...")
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
    components.html(TYPING_HTML.replace("__TEXT__", payload), height=680, scrolling=False)


if st.session_state.stage == "input":
    input_screen()
else:
    practice_screen()
