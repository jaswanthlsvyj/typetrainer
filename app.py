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
if "pad_ver" not in st.session_state:
    st.session_state.pad_ver = 0

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap');

      :root {
        --bg-app: #18191b;
        --bg-card: #222428;
        --bg-elev: #2c2f35;
        --border: #31353c;
        --text-main: #dcdfe4;
        --text-muted: #7f858f;
        --accent: #e5b828;
      }

      .stApp, [data-testid="stAppViewContainer"] {
        background-color: var(--bg-app) !important;
        color: var(--text-main) !important;
        font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace !important;
      }

      [data-testid="stHeader"] {
        background-color: var(--bg-app) !important;
        border-bottom: 1px solid #24272c;
      }

      .block-container {
        max-width: 1020px !important;
        padding-top: 3.75rem !important;
        padding-bottom: 1.25rem !important;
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
        border-radius: 12px;
        padding: 12px 20px;
        margin-bottom: 14px;
      }
      .app-header-inline {
        display: flex;
        align-items: center;
        justify-content: flex-end;
        gap: 12px;
        height: 40px;
      }
      .app-title {
        font-size: 18px;
        font-weight: 600;
        color: var(--text-main);
        margin: 0;
        letter-spacing: 0.01em;
        line-height: 1;
      }
      .app-pill {
        font-size: 11px;
        font-weight: 500;
        color: var(--accent);
        background: rgba(229, 184, 40, 0.12);
        border: 1px solid rgba(229, 184, 40, 0.30);
        padding: 4px 10px;
        border-radius: 999px;
        line-height: 1.2;
      }

      .pad-sub {
        color: var(--text-muted) !important;
        font-size: 13px;
        margin: 0 0 12px;
      }
      .pad-meta {
        display: flex;
        justify-content: flex-end;
        gap: 18px;
        font-size: 12px;
        color: var(--text-muted);
        align-items: center;
        min-height: 38px;
      }
      .pad-meta span strong {
        color: var(--accent);
        font-weight: 600;
      }

      [data-testid="stTextArea"] textarea {
        background-color: var(--bg-card) !important;
        color: var(--text-main) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace !important;
        font-size: 14px !important;
        line-height: 1.65 !important;
        padding: 16px 18px !important;
      }
      [data-testid="stTextArea"] textarea:focus {
        border-color: rgba(229, 184, 40, 0.65) !important;
        box-shadow: 0 0 0 1px rgba(229, 184, 40, 0.45) !important;
      }

      .stButton > button {
        background-color: var(--bg-elev) !important;
        color: var(--text-main) !important;
        border: 1px solid #3c4048 !important;
        border-radius: 9px !important;
        font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace !important;
        font-size: 13px !important;
        height: 40px !important;
        min-height: 40px !important;
        padding: 0 16px !important;
        white-space: nowrap !important;
        box-shadow: none !important;
        transition: background-color 0.14s ease, border-color 0.14s ease;
      }
      .stButton > button:hover {
        background-color: #363a41 !important;
        border-color: #505660 !important;
      }
      .stButton > button:focus,
      .stButton > button:focus-visible,
      .stButton > button:active {
        outline: none !important;
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 2px rgba(229, 184, 40, 0.25) !important;
        color: var(--text-main) !important;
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
      .stButton > button[kind="primary"]:focus,
      .stButton > button[kind="primary"]:focus-visible,
      .stButton > button[kind="primary"]:active {
        color: #18191b !important;
      }

      /* Collapse zero-height helper iframes so they never add vertical gaps */
      [data-testid="stElementContainer"]:has(iframe[height="0"]),
      .element-container:has(iframe[height="0"]) {
        display: none !important;
        margin: 0 !important;
        padding: 0 !important;
      }

      /* Keep Streamlit columns tightly aligned */
      [data-testid="stHorizontalBlock"] {
        align-items: center !important;
      }

      [data-testid="stAlert"] {
        background-color: rgba(229, 184, 40, 0.10) !important;
        border: 1px solid rgba(229, 184, 40, 0.35) !important;
        color: var(--text-main) !important;
        border-radius: 10px !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

TYPING_HTML = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap');
  * { box-sizing: border-box; }
  html, body {
    height: 100%;
    margin: 0;
    padding: 0;
    background: #18191b;
    color: #dcdfe4;
    font-family: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, monospace;
    overflow: hidden;
    -webkit-font-smoothing: antialiased;
  }

  .app {
    display: flex;
    flex-direction: column;
    gap: 14px;
    padding: 2px 2px 10px;
  }

  /* Controls toolbar — native HTML flex row so buttons never shift */
  .toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    height: 40px;
  }
  .toolbar-group {
    display: flex;
    align-items: center;
    gap: 8px;
    height: 40px;
  }

  .size-stepper {
    display: inline-flex;
    align-items: center;
    height: 38px;
    background: #222428;
    border: 1px solid #31353c;
    border-radius: 9px;
    overflow: hidden;
  }
  .size-btn {
    width: 36px;
    height: 36px;
    border: none;
    background: transparent;
    color: #dcdfe4;
    font-family: inherit;
    font-size: 16px;
    line-height: 1;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    transition: background-color 0.12s ease, color 0.12s ease;
    user-select: none;
  }
  .size-btn:hover:not(:disabled) { background: #2f333a; color: #f5f7fa; }
  .size-btn:disabled { opacity: 0.35; cursor: not-allowed; }
  .size-readout {
    min-width: 52px;
    height: 36px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    color: #9ba1ab;
    border-left: 1px solid #31353c;
    border-right: 1px solid #31353c;
    user-select: none;
    font-variant-numeric: tabular-nums;
  }

  .ctrl-btn {
    height: 38px;
    min-width: 108px;
    padding: 0 14px;
    border-radius: 9px;
    border: 1px solid #3c4048;
    background: #2c2f35;
    color: #dcdfe4;
    font-family: inherit;
    font-size: 13px;
    font-weight: 500;
    line-height: 1;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 7px;
    white-space: nowrap;
    user-select: none;
    transition: background-color 0.12s ease, border-color 0.12s ease, color 0.12s ease;
  }
  .ctrl-btn:hover:not(:disabled) {
    background: #363a41;
    border-color: #505660;
  }
  .ctrl-btn:focus-visible {
    outline: none;
    border-color: #e5b828;
    box-shadow: 0 0 0 2px rgba(229, 184, 40, 0.25);
  }
  .ctrl-btn:disabled {
    opacity: 0.42;
    cursor: not-allowed;
  }
  .ctrl-btn.is-paused {
    background: rgba(229, 184, 40, 0.14);
    border-color: rgba(229, 184, 40, 0.55);
    color: #f0c83c;
  }
  .ctrl-btn.is-paused:hover:not(:disabled) {
    background: rgba(229, 184, 40, 0.22);
    border-color: #e5b828;
  }
  .ctrl-btn.reset-btn {
    min-width: 96px;
  }

  /* Stats bar */
  .stats {
    display: flex;
    border: 1px solid #31353c;
    border-radius: 12px;
    background: #222428;
    overflow: hidden;
  }
  .stat {
    flex: 1 1 0;
    padding: 11px 18px;
    border-right: 1px solid #31353c;
    min-width: 90px;
  }
  .stat:last-child { border-right: none; }
  .stat .l {
    font-size: 11px;
    color: #7f858f;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    line-height: 1.2;
  }
  .stat .v {
    font-size: clamp(17px, 2.5vw, 22px);
    font-weight: 600;
    color: #f0f2f5;
    margin-top: 3px;
    line-height: 1.2;
    font-variant-numeric: tabular-nums;
  }
  .stat .v.words-accent {
    color: #e5b828;
  }

  /* Typing card */
  .stage {
    position: relative;
    background: #222428;
    border: 1px solid #31353c;
    border-radius: 14px;
    padding: 20px 28px 18px;
    cursor: text;
    overflow: hidden;
    transition: border-color 0.14s ease, box-shadow 0.14s ease;
  }
  .stage.focused {
    border-color: rgba(229, 184, 40, 0.55);
    box-shadow: 0 0 0 1px rgba(229, 184, 40, 0.18);
  }
  .stage.paused .text {
    opacity: 0.48;
  }

  .progress-track {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2.5px;
    background: rgba(255, 255, 255, 0.04);
  }
  .progress-fill {
    height: 100%;
    width: 0%;
    background: #e5b828;
    transition: width 0.12s ease-out;
  }

  .stage-status-row {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    height: 24px;
    margin-bottom: 10px;
  }
  .status-pill {
    font-size: 11px;
    line-height: 1;
    padding: 5px 10px;
    border-radius: 999px;
    color: #9ba1ab;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.08);
    user-select: none;
    white-space: nowrap;
  }
  .status-pill.hidden { visibility: hidden; }
  .status-pill.warn {
    color: #f0c83c;
    background: rgba(229, 184, 40, 0.12);
    border-color: rgba(229, 184, 40, 0.35);
  }
  .status-pill.err {
    color: #ff8591;
    background: rgba(224, 82, 96, 0.14);
    border-color: rgba(224, 82, 96, 0.40);
  }
  .status-pill.done {
    color: #93e49c;
    background: rgba(70, 175, 92, 0.14);
    border-color: rgba(70, 175, 92, 0.38);
  }

  .text-shell {
    position: relative;
  }
  .text-shell::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 28px;
    pointer-events: none;
    background: linear-gradient(to bottom, rgba(34, 36, 40, 0), rgba(34, 36, 40, 0.96));
    opacity: 0;
    transition: opacity 0.15s ease;
  }
  .text-shell.has-more::after { opacity: 1; }

  .text {
    position: relative;
    height: 264px;
    padding: 0 2px;
    overflow: hidden;
    font-size: __FONT_SIZE__px;
    line-height: 1.62;
    color: #5f646d;
    white-space: pre-wrap;
    word-break: break-word;
    overflow-wrap: anywhere;
    letter-spacing: 0.01em;
    user-select: none;
  }

  .ch.ok { color: #e2e5ea; }
  .ch.bad {
    color: #ff5c6c;
    background: rgba(224, 82, 96, 0.22);
    border-bottom: 2px solid #ff5c6c;
    border-radius: 2px;
  }
  .ch.bad.sp {
    background: rgba(224, 82, 96, 0.32);
  }
  .ch.word-err {
    border-bottom: 2px solid rgba(224, 82, 96, 0.65);
  }

  .ch.nl .nl-badge {
    font-size: 0.62em;
    color: #4f545d;
    vertical-align: middle;
    margin-left: 1px;
    user-select: none;
  }
  .ch.nl.ok .nl-badge {
    color: #6c7482;
  }
  .ch.nl.bad {
    background: rgba(224, 82, 96, 0.26);
    border-bottom: none;
  }
  .ch.nl.bad .nl-badge {
    color: #ff5c6c;
    text-decoration: underline;
    text-decoration-color: #ff5c6c;
    text-underline-offset: 3px;
  }

  .ch.cur {
    position: relative;
    color: #9ba1ab;
  }
  .ch.cur::before {
    content: "";
    position: absolute;
    left: -1px;
    top: 0.14em;
    bottom: 0.12em;
    width: 2.5px;
    background: #e5b828;
    border-radius: 2px;
    animation: blink 1.05s steps(1, end) infinite;
  }
  .stage.paused .ch.cur::before {
    animation: none;
    opacity: 0.6;
  }
  @keyframes blink {
    0%, 49% { opacity: 1; }
    50%, 100% { opacity: 0.15; }
  }

  textarea#box {
    position: absolute;
    top: 0;
    left: 0;
    width: 1px;
    height: 1px;
    opacity: 0;
    border: 0;
    padding: 0;
    margin: 0;
    pointer-events: none;
    resize: none;
  }

  .stage-footer {
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid #2b2e34;
    height: 58px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .hint {
    font-size: 12px;
    color: #787e88;
    text-align: center;
    line-height: 1.4;
    user-select: none;
  }

  .done-bar {
    display: none;
    width: 100%;
    height: 42px;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 0 12px;
    border-radius: 10px;
    background: rgba(54, 148, 76, 0.14);
    border: 1px solid rgba(82, 185, 105, 0.36);
    color: #a9ebb0;
    font-size: 13px;
  }
  .done-bar.visible { display: flex; }
  .done-summary { line-height: 1.35; }
  .done-btn {
    flex: 0 0 auto;
    height: 32px;
    padding: 0 14px;
    border-radius: 8px;
    border: 1px solid rgba(147, 228, 156, 0.45);
    background: rgba(70, 175, 92, 0.22);
    color: #d8f8dc;
    font-family: inherit;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
  }
  .done-btn:hover { background: rgba(70, 175, 92, 0.34); }
</style>
</head>
<body>
  <div class="app">
    <div class="toolbar">
      <div class="toolbar-group">
        <div class="size-stepper" role="group" aria-label="Text size">
          <button type="button" class="size-btn" id="btn-dec" title="Decrease text size" aria-label="Decrease text size">−</button>
          <div class="size-readout" id="size-readout">__FONT_SIZE__px</div>
          <button type="button" class="size-btn" id="btn-inc" title="Increase text size" aria-label="Increase text size">+</button>
        </div>
      </div>
      <div class="toolbar-group">
        <button type="button" class="ctrl-btn" id="btn-pause" disabled title="Pause or resume (Esc)">⏸ Pause</button>
        <button type="button" class="ctrl-btn reset-btn" id="btn-reset" title="Reset progress">⟲ Reset</button>
      </div>
    </div>

    <div class="stats">
      <div class="stat"><div class="l">Speed (WPM)</div><div class="v" id="wpm">–</div></div>
      <div class="stat"><div class="l">Accuracy</div><div class="v" id="acc">–</div></div>
      <div class="stat"><div class="l">Time</div><div class="v" id="time">0:00</div></div>
      <div class="stat"><div class="l">Words</div><div class="v words-accent" id="words">0/0</div></div>
    </div>

    <div class="stage" id="stage">
      <div class="progress-track"><div class="progress-fill" id="progress-fill"></div></div>
      <div class="stage-status-row">
        <div class="status-pill" id="status">Click to start typing</div>
      </div>
      <div class="text-shell" id="text-shell">
        <div class="text" id="text"></div>
      </div>
      <textarea id="box" spellcheck="false" autocomplete="off"
                autocapitalize="off" autocorrect="off" aria-label="Typing input"></textarea>
      <div class="stage-footer">
        <div class="hint" id="hint">Esc to pause · Backspace fixes mistakes · Tab indents code</div>
        <div class="done-bar" id="done">
          <div class="done-summary" id="done-summary"></div>
          <button type="button" class="done-btn" id="btn-again">Practice again</button>
        </div>
      </div>
    </div>
  </div>

<script>
const TARGET = __TEXT__;
const MIN_FONT = 16;
const MAX_FONT = 44;
const FONT_STEP = 2;
const STORAGE_KEY = "typetrainer_font_size";

const $ = id => document.getElementById(id);
const disp = $("text");
const textShell = $("text-shell");
const stage = $("stage");
const ta = $("box");
const btnDec = $("btn-dec");
const btnInc = $("btn-inc");
const btnPause = $("btn-pause");
const btnReset = $("btn-reset");
const btnAgain = $("btn-again");
const statusEl = $("status");
const hintEl = $("hint");
const doneEl = $("done");
const doneSummaryEl = $("done-summary");
const progressFill = $("progress-fill");

let fontSize = __FONT_SIZE__;
try {
  const saved = parseInt(localStorage.getItem(STORAGE_KEY) || "", 10);
  if (!Number.isNaN(saved) && saved >= MIN_FONT && saved <= MAX_FONT) {
    fontSize = saved;
  }
} catch (e) {}

// Pre-compute word boundaries and per-character word lookup once
const WORDS = [];
const wordOfChar = new Int32Array(TARGET.length);
wordOfChar.fill(-1);
{
  let i = 0;
  while (i < TARGET.length) {
    if (/\s/.test(TARGET[i])) { i++; continue; }
    const startIdx = i;
    while (i < TARGET.length && !/\s/.test(TARGET[i])) {
      wordOfChar[i] = WORDS.length;
      i++;
    }
    WORDS.push({ start: startIdx, end: i });
  }
}
const TOTAL_WORDS = WORDS.length;

// Build character spans once so every keystroke is O(changed range)
const charSpans = new Array(TARGET.length);
{
  const frag = document.createDocumentFragment();
  for (let i = 0; i < TARGET.length; i++) {
    const c = TARGET[i];
    const sp = document.createElement("span");
    if (c === "\n") {
      sp.className = "ch nl";
      const badge = document.createElement("span");
      badge.className = "nl-badge";
      badge.textContent = "↵";
      sp.appendChild(badge);
      sp.appendChild(document.createTextNode("\n"));
    } else {
      sp.className = c === " " ? "ch sp" : "ch";
      sp.textContent = c;
    }
    charSpans[i] = sp;
    frag.appendChild(sp);
  }
  disp.appendChild(frag);
}

let start = null;
let timer = null;
let finished = false;
let paused = false;
let pausedAt = null;
let isFocused = false;
let isComposing = false;
let totalKeys = 0;
let correctKeys = 0;
let prevLen = 0;
let prevCurIdx = -1;

function applyFontSize(size, persist) {
  fontSize = Math.max(MIN_FONT, Math.min(MAX_FONT, size));
  disp.style.fontSize = fontSize + "px";
  $("size-readout").textContent = fontSize + "px";
  btnDec.disabled = fontSize <= MIN_FONT;
  btnInc.disabled = fontSize >= MAX_FONT;
  if (persist) {
    try { localStorage.setItem(STORAGE_KEY, String(fontSize)); } catch (e) {}
  }
  scrollToCursor();
  updateOverflowFade();
}

function pinCaretToEnd() {
  const len = ta.value.length;
  try { ta.setSelectionRange(len, len); } catch (e) {}
}

function focusInput() {
  if (finished) return;
  try { ta.focus({ preventScroll: true }); } catch (e) { ta.focus(); }
  pinCaretToEnd();
}

function countCompletedWords(len) {
  let lo = 0, hi = WORDS.length;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (WORDS[mid].end <= len) lo = mid + 1;
    else hi = mid;
  }
  return lo;
}

function countErrors(v) {
  let errs = 0;
  for (let i = 0; i < v.length && i < TARGET.length; i++) {
    if (v[i] !== TARGET[i]) errs++;
  }
  return errs;
}

function updateWordErr(wIdx, v) {
  if (wIdx < 0 || wIdx >= WORDS.length) return;
  const w = WORDS[wIdx];
  let hasErr = false;
  for (let j = w.start; j < w.end && j < v.length; j++) {
    if (v[j] !== TARGET[j]) { hasErr = true; break; }
  }
  for (let j = w.start; j < w.end; j++) {
    const sp = charSpans[j];
    const shouldMark = hasErr && j < v.length && v[j] === TARGET[j];
    sp.classList.toggle("word-err", shouldMark);
  }
}

function updateCharRange(fromIdx, toIdx, v) {
  const lo = Math.max(0, fromIdx);
  const hi = Math.min(TARGET.length, toIdx);
  const touchedWords = new Set();

  for (let i = lo; i < hi; i++) {
    const sp = charSpans[i];
    if (i < v.length) {
      const ok = v[i] === TARGET[i];
      sp.classList.toggle("ok", ok);
      sp.classList.toggle("bad", !ok);
    } else {
      sp.classList.remove("ok", "bad", "word-err");
    }
    const wIdx = wordOfChar[i];
    if (wIdx !== -1) touchedWords.add(wIdx);
  }

  for (const wIdx of touchedWords) updateWordErr(wIdx, v);
}

function updateCursor(v) {
  const nextCurIdx = (!finished && isFocused && v.length < TARGET.length) ? v.length : -1;
  if (prevCurIdx !== -1 && prevCurIdx < charSpans.length && prevCurIdx !== nextCurIdx) {
    charSpans[prevCurIdx].classList.remove("cur");
  }
  if (nextCurIdx !== -1) {
    charSpans[nextCurIdx].classList.add("cur");
  }
  prevCurIdx = nextCurIdx;
}

function updateOverflowFade() {
  const hasMore = (disp.scrollHeight - disp.scrollTop - disp.clientHeight) > 6;
  textShell.classList.toggle("has-more", hasMore);
}

function scrollToCursor() {
  if (!TARGET.length) { disp.scrollTop = 0; return; }
  const idx = Math.min(ta.value.length, TARGET.length - 1);
  const el = charSpans[idx];
  if (!el) return;
  const lineH = parseFloat(getComputedStyle(disp).lineHeight) || (fontSize * 1.62);
  const desiredTop = Math.max(0, el.offsetTop - lineH);
  disp.scrollTop = desiredTop;
  updateOverflowFade();
}

function updateStatus(v) {
  statusEl.className = "status-pill";
  if (finished) {
    statusEl.textContent = "Completed";
    statusEl.classList.add("done");
    return;
  }
  if (paused) {
    statusEl.textContent = "Paused · Esc or type to resume";
    statusEl.classList.add("warn");
    return;
  }
  if (v.length === TARGET.length && v !== TARGET) {
    const errs = countErrors(v);
    statusEl.textContent = errs === 1
      ? "1 mistake left · Backspace to fix"
      : errs + " mistakes left · Backspace to fix";
    statusEl.classList.add("err");
    return;
  }
  if (!isFocused) {
    statusEl.textContent = start ? "Click card to continue" : "Click to start typing";
    return;
  }
  statusEl.classList.add("hidden");
  statusEl.textContent = "";
}

function updatePauseButton() {
  btnPause.disabled = !start || finished;
  if (paused) {
    btnPause.textContent = "▶ Resume";
    btnPause.classList.add("is-paused");
  } else {
    btnPause.textContent = "⏸ Pause";
    btnPause.classList.remove("is-paused");
  }
}

function updateProgressUI(v) {
  const doneWords = finished ? TOTAL_WORDS : countCompletedWords(v.length);
  $("words").textContent = doneWords + "/" + TOTAL_WORDS;
  const pct = TARGET.length ? Math.min(100, (v.length / TARGET.length) * 100) : 0;
  progressFill.style.width = pct.toFixed(2) + "%";
}

function fmtTime(s) {
  s = Math.max(0, Math.floor(s));
  return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
}

function updateStats() {
  if (!start) {
    $("wpm").textContent = "–";
    $("acc").textContent = "–";
    $("time").textContent = "0:00";
    return;
  }
  const now = paused ? pausedAt : Date.now();
  const secs = Math.max(0, (now - start) / 1000);
  const v = ta.value;
  let good = 0;
  for (let i = 0; i < v.length && i < TARGET.length; i++) {
    if (v[i] === TARGET[i]) good++;
  }
  const mins = Math.max(secs, 1) / 60;
  $("wpm").textContent = Math.round((good / 5) / mins);
  $("acc").textContent = (totalKeys ? Math.round((correctKeys / totalKeys) * 100) : 100) + "%";
  $("time").textContent = fmtTime(secs);
}

function startTimerIfNeeded() {
  if (!start && ta.value.length > 0) {
    start = Date.now();
    timer = setInterval(updateStats, 200);
    updatePauseButton();
  }
}

function pauseNow() {
  if (!start || finished || paused) return;
  paused = true;
  pausedAt = Date.now();
  clearInterval(timer);
  timer = null;
  stage.classList.add("paused");
  updatePauseButton();
  updateStatus(ta.value);
  updateStats();
}

function resumeNow() {
  if (!paused) return;
  start += Date.now() - pausedAt;
  paused = false;
  pausedAt = null;
  stage.classList.remove("paused");
  timer = setInterval(updateStats, 200);
  updatePauseButton();
  updateStatus(ta.value);
}

function finishSession() {
  finished = true;
  paused = false;
  pausedAt = null;
  isFocused = false;
  stage.classList.remove("focused", "paused");
  clearInterval(timer);
  timer = null;
  ta.disabled = true;
  updateStats();
  updateProgressUI(ta.value);
  updateCursor(ta.value);
  updatePauseButton();
  updateStatus(ta.value);
  hintEl.style.display = "none";
  doneEl.classList.add("visible");
  doneSummaryEl.textContent =
    "Done · " + $("wpm").textContent + " WPM · " +
    $("acc").textContent + " accuracy · " +
    $("time").textContent;
}

function resetNow(shouldFocus) {
  clearInterval(timer);
  timer = null;
  start = null;
  finished = false;
  paused = false;
  pausedAt = null;
  isComposing = false;
  totalKeys = 0;
  correctKeys = 0;

  const oldLen = prevLen;
  ta.disabled = false;
  ta.value = "";
  prevLen = 0;

  stage.classList.remove("paused");
  hintEl.style.display = "";
  doneEl.classList.remove("visible");

  updateCharRange(0, Math.max(oldLen, 1), "");
  disp.scrollTop = 0;
  updateOverflowFade();
  updateProgressUI("");
  updateStats();
  updatePauseButton();

  if (shouldFocus) {
    isFocused = true;
    stage.classList.add("focused");
    focusInput();
  }
  updateCursor("");
  updateStatus("");
}

function handleValueChange(explicitKeyDelta) {
  if (finished) return;
  let v = ta.value;
  if (v.length > TARGET.length) {
    v = v.slice(0, TARGET.length);
    ta.value = v;
  }

  if (v.length > 0 && paused) resumeNow();
  startTimerIfNeeded();

  if (v.length > prevLen) {
    if (typeof explicitKeyDelta === "number") {
      totalKeys += explicitKeyDelta;
      correctKeys += explicitKeyDelta;
    } else {
      for (let i = prevLen; i < v.length; i++) {
        totalKeys++;
        if (v[i] === TARGET[i]) correctKeys++;
      }
    }
  }

  const fromIdx = Math.min(prevLen, v.length);
  const toIdx = Math.max(prevLen, v.length);
  prevLen = v.length;

  updateCharRange(fromIdx, toIdx, v);
  updateCursor(v);
  updateProgressUI(v);
  updateStatus(v);
  updateStats();
  scrollToCursor();
  pinCaretToEnd();

  if (v === TARGET && TARGET.length > 0) finishSession();
}

// Keep toolbar buttons from stealing focus while resizing font
[btnDec, btnInc].forEach(btn => {
  btn.addEventListener("mousedown", e => e.preventDefault());
});

btnDec.addEventListener("click", () => applyFontSize(fontSize - FONT_STEP, true));
btnInc.addEventListener("click", () => applyFontSize(fontSize + FONT_STEP, true));

btnPause.addEventListener("mousedown", e => e.preventDefault());
btnPause.addEventListener("click", () => {
  if (!start || finished) return;
  if (paused) {
    resumeNow();
    focusInput();
  } else {
    pauseNow();
  }
});

btnReset.addEventListener("mousedown", e => e.preventDefault());
btnReset.addEventListener("click", () => resetNow(true));
btnAgain.addEventListener("click", () => resetNow(true));

stage.addEventListener("click", () => {
  if (finished) return;
  if (paused) resumeNow();
  focusInput();
});

ta.addEventListener("focus", () => {
  if (finished) return;
  isFocused = true;
  stage.classList.add("focused");
  pinCaretToEnd();
  updateCursor(ta.value);
  updateStatus(ta.value);
});

ta.addEventListener("blur", () => {
  isFocused = false;
  stage.classList.remove("focused");
  updateCursor(ta.value);
  updateStatus(ta.value);
});

ta.addEventListener("keydown", e => {
  // Keep Tab from moving focus away; also indent 4 spaces when line expects them
  if (e.key === "Tab") {
    e.preventDefault();
    if (finished || isComposing) return;
    const pos = ta.value.length;
    if (TARGET.slice(pos, pos + 4) === "    ") {
      const lineStart = TARGET.lastIndexOf("\n", pos - 1) + 1;
      if (/^ *$/.test(TARGET.slice(lineStart, pos))) {
        ta.value += "    ";
        handleValueChange(1);
      }
    }
    return;
  }

  // Block caret-moving keys & undo/redo so input always appends at the end
  const navKeys = [
    "ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
    "Home", "End", "PageUp", "PageDown"
  ];
  if (navKeys.includes(e.key)) {
    e.preventDefault();
    return;
  }
  if ((e.metaKey || e.ctrlKey) && ["z", "y", "a"].includes(e.key.toLowerCase())) {
    e.preventDefault();
    return;
  }
});

ta.addEventListener("compositionstart", () => { isComposing = true; });
ta.addEventListener("compositionend", () => {
  isComposing = false;
  handleValueChange();
});

ta.addEventListener("input", () => {
  if (isComposing) return;
  handleValueChange();
});

ta.addEventListener("paste", e => e.preventDefault());
ta.addEventListener("drop", e => e.preventDefault());
window.addEventListener("keydown", e => {
  if (e.key === "Escape") {
    e.preventDefault();
    if (!start || finished) return;
    if (paused) {
      resumeNow();
      focusInput();
    } else {
      pauseNow();
    }
  }
});

window.addEventListener("resize", () => {
  scrollToCursor();
  updateOverflowFade();
});

applyFontSize(fontSize, false);
updateProgressUI("");
updatePauseButton();
updateStatus("");
updateOverflowFade();
// Auto-focus when entering practice mode when allowed by browser
setTimeout(() => { if (!finished) focusInput(); }, 60);
</script>
</body>
</html>
"""


def clean_text(raw: str) -> str:
    raw = (
        raw.replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("\t", "    ")
        .replace("\u00a0", " ")
        .replace("\u2018", "'")
        .replace("\u2019", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
    )
    lines = [ln.rstrip() for ln in raw.split("\n")]
    return "\n".join(lines).strip("\n")


def render_pad_header(mode_label: str):
    st.markdown(
        f"""
        <div class="app-header">
          <div class="app-title">⌨ Typing Practice</div>
          <div class="app-pill">{mode_label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def inject_live_pad_counter():
    components.html(
        r"""
        <script>
        (function() {
          const parentDoc = window.parent.document;
          function cleanText(raw) {
            return (raw || '')
              .replace(/\r\n/g, '\n')
              .replace(/\r/g, '\n')
              .replace(/\t/g, '    ')
              .replace(/\u00a0/g, ' ')
              .replace(/[\u2018\u2019]/g, "'")
              .replace(/[\u201c\u201d]/g, '"')
              .split('\n')
              .map(l => l.replace(/\s+$/g, ''))
              .join('\n')
              .replace(/^\n+|\n+$/g, '');
          }
          function bind() {
            const ta = parentDoc.querySelector('[data-testid="stTextArea"] textarea');
            const wordsEl = parentDoc.getElementById('live-words-count');
            const charsEl = parentDoc.getElementById('live-chars-count');
            if (!ta || !wordsEl || !charsEl) return false;
            if (ta.dataset.liveBound === '1') return true;
            ta.dataset.liveBound = '1';

            const update = () => {
              const cleaned = cleanText(ta.value);
              const trimmed = cleaned.trim();
              wordsEl.textContent = trimmed ? trimmed.split(/\s+/).length : 0;
              charsEl.textContent = cleaned.length;
            };

            ta.addEventListener('input', update);
            ta.addEventListener('change', update);
            ta.addEventListener('paste', () => setTimeout(update, 0));
            update();
            return true;
          }
          let tries = 0;
          const id = setInterval(() => {
            if (bind() || ++tries > 50) clearInterval(id);
          }, 100);
        })();
        </script>
        """,
        height=0,
    )


def input_screen():
    render_pad_header("Text Pad")
    st.markdown(
        '<div class="pad-sub">Paste any passage or code below to load it into the typing card.</div>',
        unsafe_allow_html=True,
    )

    raw = st.text_area(
        "Your text",
        value=st.session_state.raw,
        height=280,
        placeholder="Paste your text or code here...",
        label_visibility="collapsed",
        key=f"pad_ta_{st.session_state.pad_ver}",
    )

    cleaned_preview = clean_text(raw)
    char_count = len(cleaned_preview)
    word_count = len(cleaned_preview.split()) if cleaned_preview.strip() else 0

    col_start, col_clear, col_meta = st.columns([1.2, 0.9, 3.4], vertical_alignment="center")
    with col_start:
        start_clicked = st.button("Practice →", type="primary", use_container_width=True)
    with col_clear:
        clear_clicked = st.button("Clear", use_container_width=True)
    with col_meta:
        st.markdown(
            f'<div class="pad-meta">'
            f'<span><strong id="live-words-count">{word_count}</strong> words</span>'
            f'<span><strong id="live-chars-count">{char_count}</strong> chars</span>'
            f'</div>',
            unsafe_allow_html=True,
        )

    inject_live_pad_counter()

    if clear_clicked:
        st.session_state.raw = ""
        st.session_state.text = ""
        st.session_state.pad_ver += 1
        st.rerun()

    if start_clicked:
        if len(cleaned_preview.strip()) < 5:
            st.warning("Please paste a bit more text (at least 5 characters).")
        else:
            st.session_state.raw = raw
            st.session_state.text = cleaned_preview
            st.session_state.stage = "practice"
            st.rerun()


def practice_screen():
    c_back, c_title = st.columns([1.5, 4.5], vertical_alignment="center")
    with c_back:
        if st.button("← Back to pad", use_container_width=True):
            st.session_state.stage = "input"
            st.rerun()
    with c_title:
        st.markdown(
            """
            <div class="app-header-inline">
              <div class="app-title">⌨ Typing Practice</div>
              <div class="app-pill">Practice Mode</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    payload = json.dumps(st.session_state.text).replace("</", "<\\/")
    html = (
        TYPING_HTML.replace("__TEXT__", payload)
        .replace("__FONT_SIZE__", str(st.session_state.font_size))
    )
    components.html(html, height=565, scrolling=False)


if st.session_state.stage == "input":
    input_screen()
else:
    practice_screen()
