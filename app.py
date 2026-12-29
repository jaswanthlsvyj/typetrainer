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

      /* Extra top padding so Streamlit's top toolbar never overlaps the first row */
      .block-container,
      [data-testid="stMainBlockContainer"],
      [data-testid="stAppViewBlockContainer"] {
        max-width: 1020px !important;
        padding-top: 4.75rem !important;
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

      /* Collapse zero-height helper iframes without stopping script execution */
      [data-testid="stElementContainer"]:has(iframe[height="0"]),
      .element-container:has(iframe[height="0"]) {
        height: 0 !important;
        min-height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
        overflow: hidden !important;
        position: absolute !important;
        pointer-events: none !important;
      }

      /* Keep Streamlit columns tightly aligned and above the iframe */
      [data-testid="stHorizontalBlock"] {
        align-items: center !important;
        position: relative !important;
        z-index: 5 !important;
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

  /* Practice view */
  #practice-view {
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  #practice-view.hidden { display: none; }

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
  .ctrl-btn.primary {
    background: #e5b828;
    border-color: #e5b828;
    color: #18191b;
    font-weight: 600;
  }
  .ctrl-btn.primary:hover:not(:disabled) {
    background: #f0c538;
    border-color: #f0c538;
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

  /* Monkeytype-inspired results view */
  #results-view {
    display: none;
    flex-direction: column;
    justify-content: space-between;
    background: #222428;
    border: 1px solid #31353c;
    border-radius: 14px;
    padding: 36px 36px 26px;
    height: 540px;
  }
  #results-view.visible { display: flex; }

  .res-top {
    display: grid;
    grid-template-columns: 195px minmax(0, 1fr);
    gap: 28px;
    align-items: center;
    flex: 1 1 auto;
    min-height: 0;
  }

  .res-hero {
    display: flex;
    flex-direction: column;
    gap: 20px;
  }
  .res-hero-item .res-hero-lbl {
    font-size: 24px;
    font-weight: 500;
    color: #737882;
    line-height: 1.1;
    margin-bottom: 4px;
  }
  .res-hero-item .res-hero-val {
    font-size: 62px;
    font-weight: 500;
    color: #e5b828;
    line-height: 1;
    letter-spacing: -0.02em;
    font-variant-numeric: tabular-nums;
  }

  .res-chart-area {
    position: relative;
    height: 240px;
    width: 100%;
    min-width: 0;
  }
  #res-chart {
    width: 100%;
    height: 100%;
    display: block;
    overflow: visible;
  }
  .chart-tooltip {
    position: absolute;
    pointer-events: none;
    background: #18191b;
    border: 1px solid #3c4048;
    border-radius: 8px;
    padding: 7px 10px;
    font-size: 11px;
    line-height: 1.5;
    color: #dcdfe4;
    white-space: nowrap;
    opacity: 0;
    transition: opacity 0.08s ease;
    z-index: 10;
    font-variant-numeric: tabular-nums;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.35);
  }
  .chart-tooltip.visible { opacity: 1; }
  .chart-tooltip .tt-t { color: #7f858f; margin-bottom: 2px; }
  .chart-tooltip .tt-wpm { color: #e5b828; }
  .chart-tooltip .tt-raw { color: #a0a6b0; }
  .chart-tooltip .tt-err { color: #ff6b7a; }

  .res-review-area {
    display: none;
    height: 240px;
    overflow-y: auto;
    padding: 14px 18px;
    border-radius: 10px;
    background: #1b1d20;
    border: 1px solid #2d3036;
    font-size: 16px;
    line-height: 1.7;
    color: #dcdfe4;
    white-space: pre-wrap;
    word-break: break-word;
  }
  .res-review-area.visible { display: block; }
  .res-review-area .rv-bad {
    color: #ff5c6c;
    background: rgba(224, 82, 96, 0.24);
    border-bottom: 2px solid #ff5c6c;
    border-radius: 2px;
  }
  .res-review-area .rv-nl {
    font-size: 0.72em;
    color: #6c7482;
  }
  .res-review-area .rv-nl.rv-bad {
    color: #ff5c6c;
  }

  .res-grid {
    display: grid;
    grid-template-columns: 0.9fr 0.95fr 0.75fr 1.45fr 1.1fr 0.95fr;
    gap: 16px;
    margin-top: 26px;
    align-items: start;
  }
  .res-stat .rl {
    font-size: 13px;
    color: #737882;
    line-height: 1.25;
    margin-bottom: 5px;
    white-space: nowrap;
  }
  .res-stat .rv {
    font-size: clamp(20px, 2.7vw, 28px);
    font-weight: 500;
    color: #e5b828;
    line-height: 1.15;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }
  .res-stat .rv.rv-sm {
    font-size: 15px;
    line-height: 1.35;
    white-space: normal;
  }
  .res-stat .rv#res-chars {
    font-size: clamp(16px, 2.1vw, 25px);
  }
  .res-stat .rsub {
    font-size: 11px;
    color: #6c717a;
    margin-top: 4px;
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
  }

  .res-actions {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    margin-top: 28px;
    padding-top: 18px;
    border-top: 1px solid #2b2e34;
  }

  @media (max-width: 720px) {
    #results-view {
      padding: 24px 20px 20px;
    }
    .res-top {
      grid-template-columns: 1fr;
      gap: 16px;
    }
    .res-hero {
      flex-direction: row;
      gap: 32px;
    }
    .res-hero-item .res-hero-val { font-size: 46px; }
    .res-chart-area, .res-review-area { height: 175px; }
    .res-grid {
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px 12px;
      margin-top: 16px;
    }
    .res-stat .rv { font-size: 20px; }
  }
</style>
</head>
<body>
  <div class="app">
    <div id="practice-view">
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
          <div class="hint" id="hint">Esc to pause · Backspace optional · Mistakes won't stop completion</div>
        </div>
      </div>
    </div>

    <div id="results-view" aria-live="polite">
      <div class="res-top">
        <div class="res-hero">
          <div class="res-hero-item">
            <div class="res-hero-lbl">wpm</div>
            <div class="res-hero-val" id="res-wpm">0</div>
          </div>
          <div class="res-hero-item">
            <div class="res-hero-lbl">acc</div>
            <div class="res-hero-val" id="res-acc">0%</div>
          </div>
        </div>

        <div class="res-chart-area" id="res-chart-area">
          <svg id="res-chart" role="img" aria-label="Words per minute over time"></svg>
          <div class="chart-tooltip" id="chart-tooltip"></div>
        </div>
        <div class="res-review-area" id="res-review-area"></div>
      </div>

      <div class="res-grid">
        <div class="res-stat">
          <div class="rl">test type</div>
          <div class="rv rv-sm" id="res-type">custom</div>
        </div>
        <div class="res-stat">
          <div class="rl">other</div>
          <div class="rv rv-sm" id="res-other">–</div>
        </div>
        <div class="res-stat">
          <div class="rl">raw</div>
          <div class="rv" id="res-raw">0</div>
        </div>
        <div class="res-stat">
          <div class="rl">characters</div>
          <div class="rv" id="res-chars" title="correct / incorrect / extra / missed">0/0/0/0</div>
        </div>
        <div class="res-stat">
          <div class="rl">consistency</div>
          <div class="rv" id="res-consistency">100%</div>
        </div>
        <div class="res-stat">
          <div class="rl">time</div>
          <div class="rv" id="res-time">0s</div>
          <div class="rsub" id="res-session">00:00:00 session</div>
        </div>
      </div>

      <div class="res-actions">
        <button type="button" class="ctrl-btn primary" id="btn-again">⟲ Practice again</button>
        <button type="button" class="ctrl-btn" id="btn-review">Review text</button>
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
const practiceView = $("practice-view");
const resultsView = $("results-view");
const disp = $("text");
const textShell = $("text-shell");
const stage = $("stage");
const ta = $("box");
const btnDec = $("btn-dec");
const btnInc = $("btn-inc");
const btnPause = $("btn-pause");
const btnReset = $("btn-reset");
const btnAgain = $("btn-again");
const btnReview = $("btn-review");
const statusEl = $("status");
const progressFill = $("progress-fill");
const resChartArea = $("res-chart-area");
const resChartSvg = $("res-chart");
const resTooltip = $("chart-tooltip");
const resReviewArea = $("res-review-area");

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

// Per-second telemetry for results chart & consistency
let samples = [];
let lastSampleSec = 0;
let errorsInCurrentSec = 0;
let lastResultData = null;
let reviewVisible = false;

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

function updateStatus() {
  statusEl.className = "status-pill";
  if (paused) {
    statusEl.textContent = "Paused · Esc or type to resume";
    statusEl.classList.add("warn");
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

function fmtClock(s) {
  s = Math.max(0, Math.floor(s));
  return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
}

function fmtHMS(s) {
  s = Math.max(0, Math.round(s));
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const sec = s % 60;
  return String(h).padStart(2, "0") + ":" + String(m).padStart(2, "0") + ":" + String(sec).padStart(2, "0");
}

function fmtDuration(s) {
  s = Math.max(0, Math.round(s));
  if (s < 60) return s + "s";
  const m = Math.floor(s / 60);
  const rem = s % 60;
  return rem ? (m + "m " + rem + "s") : (m + "m");
}

function getActiveSecs() {
  if (!start) return 0;
  const now = paused ? pausedAt : Date.now();
  return Math.max(0, (now - start) / 1000);
}

function computeSpeeds(v, secs) {
  let correct = 0;
  let incorrect = 0;
  for (let i = 0; i < TARGET.length; i++) {
    if (i < v.length) {
      if (v[i] === TARGET[i]) correct++;
      else incorrect++;
    }
  }
  const mins = Math.max(secs, 0.5) / 60;
  const wpm = Math.round((correct / 5) / mins);
  const raw = Math.round((v.length / 5) / mins);
  const acc = totalKeys ? Math.round((correctKeys / totalKeys) * 100) : 100;
  return { correct, incorrect, wpm, raw, acc };
}

function recordSamplesIfDue(v, secs) {
  if (paused || !start) return;
  const wholeSec = Math.floor(secs);
  while (lastSampleSec < wholeSec) {
    lastSampleSec++;
    const sp = computeSpeeds(v, lastSampleSec);
    samples.push({
      t: lastSampleSec,
      wpm: sp.wpm,
      raw: sp.raw,
      errors: errorsInCurrentSec,
    });
    errorsInCurrentSec = 0;
  }
}

function updateStats() {
  if (!start) {
    $("wpm").textContent = "–";
    $("acc").textContent = "–";
    $("time").textContent = "0:00";
    return;
  }
  const secs = getActiveSecs();
  const v = ta.value;
  recordSamplesIfDue(v, secs);
  const sp = computeSpeeds(v, Math.max(secs, 1));
  $("wpm").textContent = sp.wpm;
  $("acc").textContent = sp.acc + "%";
  $("time").textContent = fmtClock(secs);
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
  updateStatus();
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
  updateStatus();
}

function computeConsistency(series) {
  const vals = series.map(p => p.raw).filter(v => v >= 0);
  if (vals.length <= 1) return vals.length && vals[0] === 0 ? 0 : 100;
  const mean = vals.reduce((a, b) => a + b, 0) / vals.length;
  if (mean <= 0) return 0;
  const variance = vals.reduce((a, b) => a + (b - mean) ** 2, 0) / vals.length;
  const sd = Math.sqrt(variance);
  const cov = sd / mean;
  const score = 100 * (1 - Math.tanh(cov + (cov ** 3) / 3));
  return Math.max(0, Math.min(100, Math.round(score)));
}

function downsampleSeries(series, maxPts) {
  if (series.length <= maxPts) return series;
  const out = [];
  const step = (series.length - 1) / (maxPts - 1);
  for (let i = 0; i < maxPts - 1; i++) {
    const startI = Math.round(i * step);
    const endI = Math.max(startI + 1, Math.round((i + 1) * step));
    const slice = series.slice(startI, endI);
    const last = slice[slice.length - 1];
    const avgWpm = Math.round(slice.reduce((a, b) => a + b.wpm, 0) / slice.length);
    const avgRaw = Math.round(slice.reduce((a, b) => a + b.raw, 0) / slice.length);
    const sumErr = slice.reduce((a, b) => a + b.errors, 0);
    out.push({ t: last.t, wpm: avgWpm, raw: avgRaw, errors: sumErr });
  }
  out.push(series[series.length - 1]);
  return out;
}

// Smooth Catmull-Rom spline converted to SVG cubic Bezier path
function smoothPath(pts) {
  if (!pts.length) return "";
  if (pts.length === 1) return `M ${pts[0].x} ${pts[0].y}`;
  let d = `M ${pts[0].x.toFixed(2)} ${pts[0].y.toFixed(2)}`;
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)];
    const p1 = pts[i];
    const p2 = pts[i + 1];
    const p3 = pts[Math.min(pts.length - 1, i + 2)];
    const c1x = p1.x + (p2.x - p0.x) / 6;
    const c1y = p1.y + (p2.y - p0.y) / 6;
    const c2x = p2.x - (p3.x - p1.x) / 6;
    const c2y = p2.y - (p3.y - p1.y) / 6;
    d += ` C ${c1x.toFixed(2)} ${c1y.toFixed(2)}, ${c2x.toFixed(2)} ${c2y.toFixed(2)}, ${p2.x.toFixed(2)} ${p2.y.toFixed(2)}`;
  }
  return d;
}

function niceStep(maxVal, targetLines) {
  const rough = Math.max(maxVal, 10) / targetLines;
  const steps = [10, 15, 20, 25, 30, 40, 50, 60, 75, 100, 125, 150, 200];
  for (const s of steps) {
    if (s >= rough) return s;
  }
  return Math.ceil(rough / 50) * 50;
}

function svgEl(tag, attrs) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs || {})) el.setAttribute(k, String(v));
  return el;
}

function renderResultsChart(rawSeries) {
  const rect = resChartArea.getBoundingClientRect();
  const W = Math.max(320, Math.floor(rect.width || 660));
  const H = Math.max(160, Math.floor(rect.height || 240));
  resChartSvg.innerHTML = "";
  resChartSvg.setAttribute("viewBox", `0 0 ${W} ${H}`);

  const series = downsampleSeries(rawSeries, 36);
  const padL = 52;
  const padR = 38;
  const padT = 14;
  const padB = 30;
  const plotW = W - padL - padR;
  const plotH = H - padT - padB;

  const maxSpeedRaw = Math.max(
    1,
    ...series.map(p => Math.max(p.wpm, p.raw))
  );
  const yStep = niceStep(maxSpeedRaw, 3);
  const yMax = Math.max(yStep * 3, Math.ceil(maxSpeedRaw / yStep) * yStep);
  const maxErr = Math.max(0, ...series.map(p => p.errors));

  const tMin = series[0].t;
  const tMax = Math.max(tMin + 0.1, series[series.length - 1].t);

  const xOf = t => padL + ((t - tMin) / (tMax - tMin)) * plotW;
  const yOf = val => padT + plotH - (Math.max(0, Math.min(yMax, val)) / yMax) * plotH;
  const yErrOf = err => {
    const eTop = Math.max(maxErr, 1);
    return padT + plotH - (err / eTop) * (plotH * 0.85);
  };

  // Horizontal grid + left Y labels
  for (let val = 0; val <= yMax; val += yStep) {
    const y = yOf(val);
    resChartSvg.appendChild(svgEl("line", {
      x1: padL, y1: y, x2: W - padR, y2: y,
      stroke: "#30333a", "stroke-width": 1,
    }));
    const lbl = svgEl("text", {
      x: padL - 10, y: y + 4,
      fill: "#6c717a", "font-size": 11,
      "text-anchor": "end", "font-family": "inherit",
    });
    lbl.textContent = String(val);
    resChartSvg.appendChild(lbl);
  }

  // Right Y error ticks when errors occurred
  if (maxErr > 0) {
    const errTicks = maxErr <= 3
      ? Array.from({ length: maxErr + 1 }, (_, i) => i)
      : [0, Math.ceil(maxErr / 2), maxErr];
    for (const et of errTicks) {
      const y = et === 0 ? yOf(0) : yErrOf(et);
      const lbl = svgEl("text", {
        x: W - padR + 8, y: y + 4,
        fill: "#6c717a", "font-size": 10,
        "text-anchor": "start", "font-family": "inherit",
      });
      lbl.textContent = String(et);
      resChartSvg.appendChild(lbl);
    }
  }

  // Vertical grid + X labels
  const labelIndices = new Set();
  if (series.length <= 9) {
    for (let i = 0; i < series.length; i++) labelIndices.add(i);
  } else {
    const stride = Math.ceil((series.length - 1) / 6);
    for (let i = 0; i < series.length - 1; i += stride) labelIndices.add(i);
    labelIndices.add(series.length - 1);
  }
  const lastX = xOf(series[series.length - 1].t);
  for (const idx of labelIndices) {
    const pt = series[idx];
    const x = xOf(pt.t);
    if (idx !== series.length - 1 && (lastX - x) < 38) continue;
    resChartSvg.appendChild(svgEl("line", {
      x1: x, y1: padT, x2: x, y2: padT + plotH,
      stroke: "#2b2e34", "stroke-width": 1,
    }));
    const tLabel = Number.isInteger(pt.t) ? String(pt.t) : pt.t.toFixed(2).replace(/\.?0+$/, "");
    const lbl = svgEl("text", {
      x, y: padT + plotH + 19,
      fill: "#6c717a", "font-size": 11,
      "text-anchor": "middle", "font-family": "inherit",
    });
    lbl.textContent = tLabel;
    resChartSvg.appendChild(lbl);
  }

  // Rotated axis titles
  const leftTitle = svgEl("text", {
    x: 13, y: padT + plotH / 2,
    fill: "#6c717a", "font-size": 12,
    "text-anchor": "middle",
    transform: `rotate(-90 13 ${padT + plotH / 2})`,
    "font-family": "inherit",
  });
  leftTitle.textContent = "Words per Minute";
  resChartSvg.appendChild(leftTitle);

  const rightTitle = svgEl("text", {
    x: W - 10, y: padT + plotH / 2,
    fill: "#6c717a", "font-size": 12,
    "text-anchor": "middle",
    transform: `rotate(90 ${W - 10} ${padT + plotH / 2})`,
    "font-family": "inherit",
  });
  rightTitle.textContent = "Errors";
  resChartSvg.appendChild(rightTitle);

  // Build points
  const rawPts = series.map(p => ({ x: xOf(p.t), y: yOf(p.raw), data: p }));
  const wpmPts = series.map(p => ({ x: xOf(p.t), y: yOf(p.wpm), data: p }));

  // Subtle fill under yellow WPM line
  const wpmPathStr = smoothPath(wpmPts);
  const areaPathStr =
    `${wpmPathStr} L ${wpmPts[wpmPts.length - 1].x.toFixed(2)} ${(padT + plotH).toFixed(2)}` +
    ` L ${wpmPts[0].x.toFixed(2)} ${(padT + plotH).toFixed(2)} Z`;
  const defs = svgEl("defs");
  const grad = svgEl("linearGradient", { id: "wpmGrad", x1: "0", y1: "0", x2: "0", y2: "1" });
  grad.appendChild(svgEl("stop", { offset: "0%", "stop-color": "#e5b828", "stop-opacity": "0.10" }));
  grad.appendChild(svgEl("stop", { offset: "100%", "stop-color": "#e5b828", "stop-opacity": "0.0" }));
  defs.appendChild(grad);
  resChartSvg.appendChild(defs);
  resChartSvg.appendChild(svgEl("path", { d: areaPathStr, fill: "url(#wpmGrad)" }));

  // Raw WPM grey curve
  resChartSvg.appendChild(svgEl("path", {
    d: smoothPath(rawPts),
    fill: "none",
    stroke: "#727780",
    "stroke-width": 2.4,
    "stroke-linecap": "round",
    "stroke-linejoin": "round",
  }));

  // Net WPM yellow curve
  resChartSvg.appendChild(svgEl("path", {
    d: wpmPathStr,
    fill: "none",
    stroke: "#e5b828",
    "stroke-width": 2.8,
    "stroke-linecap": "round",
    "stroke-linejoin": "round",
  }));

  // Data dots
  if (series.length <= 24) {
    for (const p of rawPts) {
      resChartSvg.appendChild(svgEl("circle", {
        cx: p.x, cy: p.y, r: 3, fill: "#727780",
      }));
    }
    for (const p of wpmPts) {
      resChartSvg.appendChild(svgEl("circle", {
        cx: p.x, cy: p.y, r: 3.2, fill: "#e5b828",
      }));
    }
  }

  // Error cross markers
  for (const p of series) {
    if (p.errors > 0) {
      const ex = xOf(p.t);
      const ey = yErrOf(p.errors);
      const r = 4;
      resChartSvg.appendChild(svgEl("line", {
        x1: ex - r, y1: ey - r, x2: ex + r, y2: ey + r,
        stroke: "#ff5c6c", "stroke-width": 1.9, "stroke-linecap": "round",
      }));
      resChartSvg.appendChild(svgEl("line", {
        x1: ex + r, y1: ey - r, x2: ex - r, y2: ey + r,
        stroke: "#ff5c6c", "stroke-width": 1.9, "stroke-linecap": "round",
      }));
    }
  }

  // Hover indicator elements
  const hoverLine = svgEl("line", {
    x1: 0, y1: padT, x2: 0, y2: padT + plotH,
    stroke: "rgba(229, 184, 40, 0.35)", "stroke-width": 1,
    "stroke-dasharray": "3 3", visibility: "hidden",
  });
  const hoverDotWpm = svgEl("circle", {
    cx: 0, cy: 0, r: 5, fill: "#e5b828", stroke: "#18191b", "stroke-width": 1.5, visibility: "hidden",
  });
  const hoverDotRaw = svgEl("circle", {
    cx: 0, cy: 0, r: 4, fill: "#8f949e", stroke: "#18191b", "stroke-width": 1.5, visibility: "hidden",
  });
  resChartSvg.appendChild(hoverLine);
  resChartSvg.appendChild(hoverDotRaw);
  resChartSvg.appendChild(hoverDotWpm);

  // Interactive hit area
  const hit = svgEl("rect", {
    x: padL, y: padT, width: plotW, height: plotH, fill: "transparent",
  });
  hit.addEventListener("mousemove", e => {
    const sr = resChartSvg.getBoundingClientRect();
    const mx = ((e.clientX - sr.left) / sr.width) * W;
    let best = 0;
    let bestDist = Infinity;
    for (let i = 0; i < wpmPts.length; i++) {
      const dist = Math.abs(wpmPts[i].x - mx);
      if (dist < bestDist) { bestDist = dist; best = i; }
    }
    const wp = wpmPts[best];
    const rp = rawPts[best];
    const d = wp.data;
    hoverLine.setAttribute("x1", wp.x);
    hoverLine.setAttribute("x2", wp.x);
    hoverLine.setAttribute("visibility", "visible");
    hoverDotWpm.setAttribute("cx", wp.x);
    hoverDotWpm.setAttribute("cy", wp.y);
    hoverDotWpm.setAttribute("visibility", "visible");
    hoverDotRaw.setAttribute("cx", rp.x);
    hoverDotRaw.setAttribute("cy", rp.y);
    hoverDotRaw.setAttribute("visibility", "visible");

    const tStr = Number.isInteger(d.t) ? (d.t + "s") : (d.t.toFixed(2) + "s");
    resTooltip.innerHTML =
      `<div class="tt-t">sec ${tStr}</div>` +
      `<div class="tt-wpm">wpm: ${d.wpm}</div>` +
      `<div class="tt-raw">raw: ${d.raw}</div>` +
      `<div class="tt-err">errors: ${d.errors}</div>`;
    resTooltip.classList.add("visible");

    const pxLeft = (wp.x / W) * sr.width;
    const tipX = pxLeft > sr.width * 0.7 ? (pxLeft - 110) : (pxLeft + 14);
    const tipY = Math.max(4, Math.min(sr.height - 86, ((wp.y / H) * sr.height) - 24));
    resTooltip.style.left = Math.max(4, tipX) + "px";
    resTooltip.style.top = tipY + "px";
  });
  hit.addEventListener("mouseleave", () => {
    hoverLine.setAttribute("visibility", "hidden");
    hoverDotWpm.setAttribute("visibility", "hidden");
    hoverDotRaw.setAttribute("visibility", "hidden");
    resTooltip.classList.remove("visible");
  });
  resChartSvg.appendChild(hit);
}

function renderReviewText(v) {
  resReviewArea.innerHTML = "";
  const frag = document.createDocumentFragment();
  for (let i = 0; i < TARGET.length; i++) {
    const c = TARGET[i];
    const ok = i < v.length && v[i] === c;
    if (c === "\n") {
      const sp = document.createElement("span");
      sp.className = ok ? "rv-nl" : "rv-nl rv-bad";
      sp.textContent = "↵";
      frag.appendChild(sp);
      frag.appendChild(document.createTextNode("\n"));
    } else {
      const sp = document.createElement("span");
      if (!ok) sp.className = "rv-bad";
      sp.textContent = c === " " && !ok ? "·" : c;
      frag.appendChild(sp);
    }
  }
  resReviewArea.appendChild(frag);
}

function finishSession() {
  if (finished) return;
  const secs = Math.max(getActiveSecs(), 0.2);
  const v = ta.value;
  recordSamplesIfDue(v, secs);
  const finalStats = computeSpeeds(v, secs);

  // Append exact final sample
  const endT = Number(secs.toFixed(2));
  if (!samples.length || (endT - samples[samples.length - 1].t) > 0.05) {
    samples.push({
      t: endT,
      wpm: finalStats.wpm,
      raw: finalStats.raw,
      errors: errorsInCurrentSec,
    });
  } else {
    samples[samples.length - 1].errors += errorsInCurrentSec;
    samples[samples.length - 1].wpm = finalStats.wpm;
    samples[samples.length - 1].raw = finalStats.raw;
    samples[samples.length - 1].t = endT;
  }
  errorsInCurrentSec = 0;

  // Ensure chart always has at least 2 points
  const chartSeries = samples.length === 1
    ? [{ t: 0, wpm: samples[0].wpm, raw: samples[0].raw, errors: 0 }, samples[0]]
    : samples.slice();

  const consistency = computeConsistency(chartSeries);

  finished = true;
  paused = false;
  pausedAt = null;
  isFocused = false;
  reviewVisible = false;
  stage.classList.remove("focused", "paused");
  clearInterval(timer);
  timer = null;
  ta.disabled = true;

  updateStats();
  updateProgressUI(v);
  updateCursor(v);
  updatePauseButton();

  // Populate Monkeytype-style results view
  $("res-wpm").textContent = finalStats.wpm;
  $("res-acc").textContent = finalStats.acc + "%";
  $("res-raw").textContent = finalStats.raw;
  $("res-chars").textContent = `${finalStats.correct}/${finalStats.incorrect}/0/0`;
  $("res-consistency").textContent = consistency + "%";
  $("res-time").textContent = fmtDuration(secs);
  $("res-session").textContent = fmtHMS(secs) + " session";

  const otherEl = $("res-other");
  if (secs < 5) {
    otherEl.innerHTML = "invalid<br>too short";
  } else if (finalStats.incorrect > 0) {
    otherEl.textContent = finalStats.incorrect === 1
      ? "1 unfixed"
      : `${finalStats.incorrect} unfixed`;
  } else {
    otherEl.textContent = "clean";
  }

  resChartArea.style.display = "";
  resReviewArea.classList.remove("visible");
  btnReview.textContent = "Review text";
  renderReviewText(v);

  lastResultData = { chartSeries, typed: v };

  practiceView.classList.add("hidden");
  resultsView.classList.add("visible");
  requestAnimationFrame(() => renderResultsChart(chartSeries));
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
  samples = [];
  lastSampleSec = 0;
  errorsInCurrentSec = 0;
  lastResultData = null;
  reviewVisible = false;

  const oldLen = prevLen;
  ta.disabled = false;
  ta.value = "";
  prevLen = 0;

  resultsView.classList.remove("visible");
  practiceView.classList.remove("hidden");
  stage.classList.remove("paused");
  resChartArea.style.display = "";
  resReviewArea.classList.remove("visible");
  btnReview.textContent = "Review text";
  resTooltip.classList.remove("visible");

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
  updateStatus();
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
        else errorsInCurrentSec++;
      }
    }
  }

  const fromIdx = Math.min(prevLen, v.length);
  const toIdx = Math.max(prevLen, v.length);
  prevLen = v.length;

  updateCharRange(fromIdx, toIdx, v);
  updateCursor(v);
  updateProgressUI(v);
  updateStatus();
  updateStats();
  scrollToCursor();
  pinCaretToEnd();

  // Finish as soon as the user reaches the end, even with uncorrected mistakes
  if (v.length >= TARGET.length && TARGET.length > 0) finishSession();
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

btnReview.addEventListener("click", () => {
  if (!finished || !lastResultData) return;
  reviewVisible = !reviewVisible;
  if (reviewVisible) {
    resChartArea.style.display = "none";
    resReviewArea.classList.add("visible");
    btnReview.textContent = "Show graph";
  } else {
    resReviewArea.classList.remove("visible");
    resChartArea.style.display = "";
    btnReview.textContent = "Review text";
    renderResultsChart(lastResultData.chartSeries);
  }
});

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
  updateStatus();
});

ta.addEventListener("blur", () => {
  isFocused = false;
  stage.classList.remove("focused");
  updateCursor(ta.value);
  updateStatus();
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
  if (finished && lastResultData && !reviewVisible) {
    renderResultsChart(lastResultData.chartSeries);
  } else {
    scrollToCursor();
    updateOverflowFade();
  }
});

applyFontSize(fontSize, false);
updateProgressUI("");
updatePauseButton();
updateStatus();
updateOverflowFade();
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


def go_to_input():
    st.session_state.stage = "input"


def clear_pad():
    st.session_state.raw = ""
    st.session_state.text = ""
    st.session_state.pad_ver += 1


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
        start_clicked = st.button("Practice →", key="btn_start", type="primary", use_container_width=True)
    with col_clear:
        st.button("Clear", key="btn_clear", on_click=clear_pad, use_container_width=True)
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
            st.warning("Please paste a bit more text (at least 5 characters).")
        else:
            st.session_state.raw = raw
            st.session_state.text = cleaned_preview
            st.session_state.stage = "practice"
            st.rerun()


def practice_screen():
    c_back, c_title = st.columns([1.6, 4.4], vertical_alignment="center")
    with c_back:
        st.button("← Back to pad", key="btn_back", on_click=go_to_input, use_container_width=True)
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
