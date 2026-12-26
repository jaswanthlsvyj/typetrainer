import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Typing Practice", page_icon="⌨️", layout="wide")

if "stage" not in st.session_state:
    st.session_state.stage = "input"
if "text" not in st.session_state:
    st.session_state.text = ""

TYPING_HTML = """
<style>
  * { box-sizing: border-box; }
  body { margin:0; background:#121212; color:#eee;
         font-family: -apple-system, "Segoe UI", Roboto, sans-serif; }
  .stats { display:flex; gap:0; border-bottom:1px solid #2a2a2a; }
  .stat { padding:10px 28px; border-right:1px solid #2a2a2a; min-width:110px; }
  .stat .l { font-size:12px; color:#999; }
  .stat .v { font-size:26px; font-weight:600; }
  .wrap { max-width:820px; margin:28px auto; padding:0 16px; }
  .text { font-size:24px; line-height:2; color:#8a8a8a; white-space:pre-wrap;
          word-break:break-word; }
  .ok { color:#fff; }
  .bad { color:#ff6b6b; background:rgba(255,80,80,.25); border-radius:3px; }
  .cur { border-bottom:3px solid #fff; color:#ddd; }
  .hint { font-size:14px; color:#999; margin:18px 0 8px; }
  textarea { width:100%; height:150px; background:#141414; color:#fff;
             font-size:20px; padding:16px; border:2px solid #555;
             border-radius:16px; outline:none; resize:none;
             font-family:inherit; }
  textarea:focus { border-color:#fff; }
  textarea:disabled { opacity:.6; }
  .row { display:flex; justify-content:space-between; align-items:center; }
  button { background:#262626; color:#eee; border:none; padding:8px 16px;
           border-radius:10px; cursor:pointer; font-size:14px; }
  button:hover { background:#333; }
  #done { display:none; margin-top:16px; padding:14px; border-radius:12px;
          background:#1d2b1d; color:#9be79b; font-size:16px; }
</style>

<div class="stats">
  <div class="stat"><div class="l">Speed (WPM)</div><div class="v" id="wpm">–</div></div>
  <div class="stat"><div class="l">Accuracy</div><div class="v" id="acc">–</div></div>
  <div class="stat"><div class="l">Time</div><div class="v" id="time">0:00</div></div>
  <div class="stat"><div class="l">Left</div><div class="v" id="left">0</div></div>
</div>

<div class="wrap">
  <div class="row"><span></span><button id="reset">⟲ Reset</button></div>
  <div class="text" id="text"></div>
  <div class="hint">Type the text above. The clock starts with your first letter.
  You can edit or fix mistakes with backspace.</div>
  <textarea id="box" autofocus spellcheck="false" autocomplete="off"
            autocapitalize="off" autocorrect="off"></textarea>
  <div id="done"></div>
</div>

<script>
const TARGET = __TEXT__;
const box = document.getElementById("text");
const ta = document.getElementById("box");
const $ = id => document.getElementById(id);
let start = null, timer = null, finished = false;
let totalKeys = 0, correctKeys = 0, prevLen = 0;

function esc(c){ return c==="<"?"&lt;":c===">"?"&gt;":c==="&"?"&amp;":c; }

function render(){
  const v = ta.value;
  let html = "";
  for (let i = 0; i < TARGET.length; i++) {
    const ch = esc(TARGET[i]);
    let cls = "";
    if (i < v.length) cls = (v[i] === TARGET[i]) ? "ok" : "bad";
    else if (i === v.length && !finished) cls = "cur";
    html += cls ? `<span class="${cls}">${ch}</span>` : ch;
  }
  box.innerHTML = html;
  $("left").textContent = Math.max(TARGET.length - v.length, 0);
}

function fmt(s){
  s = Math.floor(s);
  return Math.floor(s/60) + ":" + String(s%60).padStart(2,"0");
}

function stats(){
  if (!start) return;
  const secs = (Date.now() - start) / 1000;
  const v = ta.value;
  let good = 0;
  for (let i = 0; i < v.length && i < TARGET.length; i++)
    if (v[i] === TARGET[i]) good++;
  const mins = Math.max(secs, 1) / 60;
  $("wpm").textContent = Math.round((good / 5) / mins);
  $("acc").textContent = (totalKeys ? Math.round(correctKeys / totalKeys * 100) : 100) + "%";
  $("time").textContent = fmt(secs);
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
  const v = ta.value;
  if (!start && v.length > 0) {
    start = Date.now();
    timer = setInterval(stats, 200);
  }
  if (v.length > prevLen) {
    for (let i = prevLen; i < v.length; i++) {
      totalKeys++;
      if (v[i] === TARGET[i]) correctKeys++;
    }
  }
  prevLen = v.length;
  if (v.length > TARGET.length) { ta.value = v.slice(0, TARGET.length); prevLen = ta.value.length; }
  render(); stats();
  if (ta.value === TARGET) finish();
});

ta.addEventListener("paste", e => e.preventDefault());

$("reset").addEventListener("click", () => {
  clearInterval(timer);
  start = null; finished = false; totalKeys = 0; correctKeys = 0; prevLen = 0;
  ta.value = ""; ta.disabled = false;
  $("wpm").textContent = "–"; $("acc").textContent = "–"; $("time").textContent = "0:00";
  $("done").style.display = "none";
  render(); ta.focus();
});

render();
ta.focus();
</script>
"""


def input_screen():
    st.title("⌨️ Typing Practice")
    st.write("Paste the text you want to practice with, then click **Practice**.")
    text = st.text_area("Your text", value=st.session_state.text, height=250,
                        placeholder="Paste your text here...")
    if st.button("Practice", type="primary"):
        cleaned = " ".join(text.split())
        if len(cleaned) < 5:
            st.warning("Please paste a bit more text (at least a few words).")
        else:
            st.session_state.text = cleaned
            st.session_state.stage = "practice"
            st.rerun()


def practice_screen():
    if st.button("← Back to pad"):
        st.session_state.stage = "input"
        st.rerun()
    payload = json.dumps(st.session_state.text).replace("</", "<\\/")
    components.html(TYPING_HTML.replace("__TEXT__", payload), height=750, scrolling=True)


if st.session_state.stage == "input":
    input_screen()
else:
    practice_screen()
