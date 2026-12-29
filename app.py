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
if "font_size" not in st.session_state:
    st.session_state.font_size = 30
if "paused" not in st.session_state:
    st.session_state.paused = False
if "cmd_seq" not in st.session_state:
    st.session_state.cmd_seq = 0
if "last_cmd" not in st.session_state:
    st.session_state.last_cmd = ""

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap');

      :root {
        --bg-app: #18191b;
        --bg-card: #25272a;
        --bg-elev: #2d3035;
        --border: #32353b;
        --text-main: #dcdfe4;
        --text-muted: #7c818a;
        --accent: #e5b828;
      }

      .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: var(--bg-app) !important;
        color: var(--text-main) !important;
        font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace !important;
      }

      [data-testid="stHeader"] {
        border-bottom: 1px solid #26292e;
      }

      .block-container {
        max-width: 1080px !important;
        padding-top: 1.5rem !important;
        padding-bottom: 1.5rem !important;
      }

      h1, h2, h3, p, label, .stMarkdown {
        font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace !important;
        color: var(--text-main) !important;
      }

      .app-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: var(--bg-card);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 14px 22px;
        margin-bottom: 14px;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.28);
      }
      .app-title {
        font-size: 20px;
        font-weight: 600;
        color: var(--text-main);
        margin: 0;
        letter-spacing: 0.02em;
      }
      .app-pill {
        font-size: 12px;
        color: var(--accent);
        background: rgba(229, 184, 40, 0.12);
        border: 1px solid rgba(229, 184, 40, 0.32);
        padding: 5px 12px;
        border-radius: 999px;
      }

      .pad-sub {
        color: var(--text-muted) !important;
        font-size: 13px;
        margin-bottom: 10px;
      }
      .pad-meta {
        display: flex;
        gap: 18px;
        font-size: 12px;
        color: var(--text-muted);
        align-items: center;
      }
      .pad-meta span strong {
        color: var(--accent);
      }

      [data-testid="stTextArea"] textarea {
        background-color: var(--bg-card) !important;
        color: var(--text-main) !important;
        border: 1px solid var(--border) !important;
        border-radius: 14px !important;
        font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace !important;
        font-size: 15px !important;
        line-height: 1.65 !important;
        padding: 18px 20px !important;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.32) !important;
      }
      [data-testid="stTextArea"] textarea:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 1px var(--accent) !important;
      }

      .stButton > button {
        background-color: var(--bg-elev) !important;
        color: var(--text-main) !important;
        border: 1px solid #3c4047 !important;
        border-radius: 9px !important;
        font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace !important;
        font-size: 13px !important;
        padding: 6px 14px !important;
        white-space: nowrap !important;
        transition: background-color 0.15s ease, border-color 0.15s ease;
      }
      .stButton > button:hover {
        background-color: #383c42 !important;
        border-color: #525862 !important;
      }
      .stButton > button[kind="primary"] {
        background-color: var(--accent) !important;
        color: #18191b !important;
        border: 1px solid var(--accent) !important;
        font-weight: 600 !important;
      }
      .stButton > button[kind="primary"]:hover {
        background-color: #f0c538 !important;
        border-color: #f0c538 !important;
      }

      .size-readout {
        text-align: center;
        font-size: 12px;
        color: var(--text-muted);
        padding-top: 6px;
        user-select: none;
      }

      [data-testid="stAlert"] {
        background-color: rgba(229, 184, 40, 0.1) !important;
        border: 1px solid rgba(229, 184, 40, 0.35) !important;
        color: var(--text-main) !important;
        border-radius: 10px !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

TYPING_HTML = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap');
  * { box-sizing: border-box; }
  html, body { height: 100%; margin: 0; }
  body {
    background: #18191b;
    color: #dcdfe4;
    display: flex;
    flex-direction: column;
    font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace;
    overflow: hidden;
  }
  .stats {
    display: flex;
    border: 1px solid #32353b;
    border-radius: 12px;
    background: #25272a;
    flex: 0 0 auto;
    overflow: hidden;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
  }
  .stat {
    flex: 1 1 0;
    padding: 10px 20px;
    border-right: 1px solid #32353b;
    min-width: 100px;
  }
  .stat:last-child { border-right: none; }
  .stat .l {
    font-size: 11px;
    color: #7c818a;
    text-transform: uppercase;
    letter-spacing: 0.08em;
  }
  .stat .v {
    font-size: 22px;
    font-weight: 600;
    color: #f0f2f5;
    margin-top: 2px;
  }

  .wrap {
    flex: 1 1 auto;
    min-height: 0;
    width: 100%;
    margin: 0 auto;
    padding: 14px 0 12px;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }

  .stage {
    position: relative;
    background: #25272a;
    border: 1px solid #32353b;
    border-radius: 14px;
    padding: 26px 32px 30px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    cursor: text;
    transition: border-color 0.15s ease;
  }
  .stage.focused {
    border-color: rgba(229, 184, 40, 0.55);
  }
  .stage.paused { opacity: 0.75; }

  .top-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .progress {
    font-size: 24px;
    font-weight: 600;
    color: #e5b828;
    letter-spacing: 0.03em;
    line-height: 1.1;
  }
  #status {
    font-size: 12px;
    color: #e5b828;
    min-height: 16px;
  }

  .ret-glyph {
    font-size: 18px;
    color: #5c6066;
    margin-top: 8px;
    margin-bottom: 10px;
    user-select: none;
  }

  .text {
    position: relative;
    height: 180px;
    overflow-y: hidden;
    font-size: __FONT_SIZE__px;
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
  .cur { position: relative; color: #8f949c; }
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
    margin-top: 14px;
    text-align: center;
  }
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
  <div class="stage" id="stage">
    <div class="top-bar">
      <div class="progress" id="progress">0/0</div>
      <div id="status"></div>
    </div>
    <div class="ret-glyph" title="Newline indicator">↵</div>
    <div class="text" id="text"></div>
    <div class="hint">Click inside the card to type · Clock starts on first keystroke · Backspace fixes mistakes · Pause and type to resume</div>
  </div>

  <textarea id="box" spellcheck="false" autocomplete="off"
            autocapitalize="off" autocorrect="off"></textarea>
  <div id="done"></div>
</div>

<script>
const TARGET = __TEXT__;
const TOTAL_WORDS = TARGET.trim() ? TARGET.trim().split(/\\s+/).length : 0;
const disp = document.getElementById("text");
const stage = document.getElementById("stage");
const ta = document.getElementById("box");
const $ = id => document.getElementById(id);

let start = null, timer = null, finished = false;
let paused = false, pausedAt = null, isFocused = false;
let totalKeys = 0, correctKeys = 0, prevLen = 0;

function esc(c) {
  return c === "<" ? "&lt;" : c === ">" ? "&gt;" : c === "&" ? "&amp;" : c;
}

function countTypedWords(v) {
  if (!v.trim()) return 0;
  // Count completed words + 1 if currently mid-word
  const endsWithSpace = /\\s$/.test(v);
  const parts = v.trim().split(/\\s+/);
  return endsWithSpace ? Math.min(parts.length, TOTAL_WORDS) : Math.min(parts.length, TOTAL_WORDS);
}

function getErrorWords(v) {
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
    const isCur = (i === v.length && !finished && isFocused);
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
    html += cls.length ? `<span class="${cls.join(" ")}">${out}</span>` : out;
  }

  disp.innerHTML = html;

  const typedWords = finished ? TOTAL_WORDS : countTypedWords(v);
  $("progress").textContent = `${typedWords}/${TOTAL_WORDS}`;
  $("words").textContent = typedWords;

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
  $("status").textContent = "⏸ Paused – click card & type to continue";
  stats();
}

function resumeNow() {
  if (!paused) return;
  start += Date.now() - pausedAt;
  paused = false;
  pausedAt = null;
  stage.classList.remove("paused");
  timer = setInterval(stats, 200);
  $("status").textContent = "";
}

function resetNow() {
  clearInterval(timer);
  start = null; finished = false; paused = false; pausedAt = null;
  totalKeys = 0; correctKeys = 0; prevLen = 0;
  ta.value = ""; ta.disabled = false;
  stage.classList.remove("paused");
  $("wpm").textContent = "–"; $("acc").textContent = "–"; $("time").textContent = "0:00";
  $("status").textContent = "";
  $("done").style.display = "none";
  disp.scrollTop = 0;
  render();
}

function finish() {
  finished = true;
  isFocused = false;
  stage.classList.remove("focused");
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
  if (finished) return;
  isFocused = true;
  stage.classList.add("focused");
  ta.focus();
  render();
});

ta.addEventListener("focus", () => {
  if (finished) return;
  isFocused = true;
  stage.classList.add("focused");
  render();
});

ta.addEventListener("blur", () => {
  isFocused = false;
  stage.classList.remove("focused");
  render();
});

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

window.addEventListener("message", (event) => {
  const data = event.data || {};
  if (data.type === "TYPING_CMD") {
    if (data.cmd === "pause") {
      if (!paused) pauseNow();
      else { resumeNow(); if (!finished) { isFocused = true; stage.classList.add("focused"); ta.focus(); render(); } }
    } else if (data.cmd === "reset") {
      resetNow();
    }
  }
});

render();
</script>
"""


def clean_text(raw: str) -> str:
    raw = raw.replace("\r\n", "\n").replace("\r", "\n").replace("\t", "    ")
    lines = [ln.rstrip() for ln in raw.split("\n")]
    return "\n".join(lines).strip("\n")


def render_header(mode_label: str):
    st.markdown(
        f"""
        <div class="app-header">
          <div class="app-title">⌨️ Typing Practice</div>
          <div class="app-pill">{mode_label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def inject_live_pad_counter():
    components.html(
        """
        <script>
        (function() {
          const parentDoc = window.parent.document;
          function bind() {
            const ta = parentDoc.querySelector('[data-testid="stTextArea"] textarea');
            const wordsEl = parentDoc.getElementById('live-words-count');
            const charsEl = parentDoc.getElementById('live-chars-count');
            if (!ta || !wordsEl || !charsEl) return false;
            if (ta.dataset.liveBound === '1') return true;
            ta.dataset.liveBound = '1';

            const update = () => {
              const raw = ta.value || '';
              const cleaned = raw.replace(/\\r\\n/g, '\\n').replace(/\\r/g, '\\n').replace(/\\t/g, '    ')
                .split('\\n').map(l => l.replace(/\\s+$/g, '')).join('\\n').replace(/^\\n+|\\n+$/g, '');
              const trimmed = cleaned.trim();
              wordsEl.textContent = trimmed ? trimmed.split(/\\s+/).length : 0;
              charsEl.textContent = cleaned.length;
            };

            ta.addEventListener('input', update);
            ta.addEventListener('paste', () => setTimeout(update, 0));
            ta.addEventListener('keyup', update);
            update();
            return true;
          }
          let tries = 0;
          const id = setInterval(() => {
            if (bind() || ++tries > 40) clearInterval(id);
          }, 100);
        })();
        </script>
        """,
        height=0,
    )


def dispatch_iframe_cmd(cmd: str):
    st.session_state.cmd_seq += 1
    st.session_state.last_cmd = cmd
    components.html(
        f"""
        <script>
        (function() {{
          const frames = window.parent.document.querySelectorAll('iframe');
          frames.forEach(f => {{
            try {{
              f.contentWindow.postMessage({{ type: 'TYPING_CMD', cmd: '{cmd}', seq: {st.session_state.cmd_seq} }}, '*');
            }} catch (e) {{}}
          }});
        }})();
        </script>
        """,
        height=0,
    )


def input_screen():
    render_header("Text Pad")
    st.markdown(
        '<div class="pad-sub">Paste any passage below to load it into the monospace typing card.</div>',
        unsafe_allow_html=True,
    )

    raw = st.text_area(
        "Your text",
        value=st.session_state.raw,
        height=260,
        placeholder="Paste your text here...",
        label_visibility="collapsed",
    )

    cleaned_preview = clean_text(raw)
    char_count = len(cleaned_preview)
    word_count = len(cleaned_preview.split()) if cleaned_preview.strip() else 0

    col_btn, col_meta = st.columns([1, 3], vertical_alignment="center")
    with col_btn:
        start_clicked = st.button("Practice →", type="primary", use_container_width=True)
    with col_meta:
        st.markdown(
            f'<div class="pad-meta">'
            f'<span><strong id="live-words-count">{word_count}</strong> words</span>'
            f'<span><strong id="live-chars-count">{char_count}</strong> chars</span>'
            f'</div>',
            unsafe_allow_html=True,
        )

    inject_live_pad_counter()

    if start_clicked:
        if len(cleaned_preview.strip()) < 5:
            st.warning("Please paste a bit more text (at least a few words).")
        else:
            st.session_state.raw = raw
            st.session_state.text = cleaned_preview
            st.session_state.paused = False
            st.session_state.stage = "practice"
            st.rerun()


def practice_screen():
    render_header("Practice Mode")

    c_back, c_minus, c_size, c_plus, c_spacer, c_pause, c_reset = st.columns(
        [1.6, 0.55, 0.75, 0.55, 2.4, 1.0, 1.0],
        vertical_alignment="center",
    )
    with c_back:
        if st.button("← Back to pad", use_container_width=True):
            st.session_state.stage = "input"
            st.session_state.paused = False
            st.rerun()
    with c_minus:
        if st.button("−", key="font_dec", use_container_width=True, help="Decrease text size"):
            st.session_state.font_size = max(18, st.session_state.font_size - 2)
            st.rerun()
    with c_size:
        st.markdown(
            f'<div class="size-readout">{st.session_state.font_size}px</div>',
            unsafe_allow_html=True,
        )
    with c_plus:
        if st.button("+", key="font_inc", use_container_width=True, help="Increase text size"):
            st.session_state.font_size = min(46, st.session_state.font_size + 2)
            st.rerun()
    with c_pause:
        pause_label = "▶ Resume" if st.session_state.paused else "⏸ Pause"
        if st.button(pause_label, key="btn_pause", use_container_width=True):
            st.session_state.paused = not st.session_state.paused
            dispatch_iframe_cmd("pause")
    with c_reset:
        if st.button("⟲ Reset", key="btn_reset", use_container_width=True):
            st.session_state.paused = False
            dispatch_iframe_cmd("reset")

    payload = json.dumps(st.session_state.text).replace("</", "<\\/")
    html = (
        TYPING_HTML.replace("__TEXT__", payload)
        .replace("__FONT_SIZE__", str(st.session_state.font_size))
    )
    components.html(html, height=540, scrolling=False)


if st.session_state.stage == "input":
    input_screen()
else:
    practice_screen()
