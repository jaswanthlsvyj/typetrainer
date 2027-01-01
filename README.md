# TypeTrainer

A fast, standalone HTML typing practice website ready for **GitHub Pages** — zero build step, zero backend required.

## Features
- **Pure HTML/CSS/JS** (`index.html`) — runs on GitHub Pages or by opening `index.html` directly.
- **Dark & Light mode** — defaults to **Dark mode** and remembers your choice in browser storage.
- **First-time name prompt** — asks for your name once, stores it in `localStorage`, and lets you switch/rename profiles anytime.
- **Text Pad with presets & saved passages** — paste custom text/code, pick built-in presets (English, Numbers & Symbols, Python, JavaScript, Formal), and bookmark favorite passages.
- **Smooth typing stage** — live WPM, accuracy, timer, progress bar, adjustable font size, pause/resume (`Esc`), Caps Lock alert, optional *Stop on error*, *Allow backspace*, and classic vintage *Typewriter sound* (synthesized locally with Web Audio — hammer clack, spacebar thunk, ratchet backspace, and carriage-return bell).
- **Dual WPM scoring (Monkeytype + Gov Exam)** — toggle anytime between **Monkeytype** (only 100% correct words count; 5 chars = 1 word) and **Gov Exam** (Gross WPM, KDPH, SSC-style full/half mistakes, Error %, and selectable `1×` / `5×` / `10×` penalty).
- **Results & History dashboard** — Monkeytype-inspired WPM/Raw/Errors curve chart, mistake review, personal best badge, historical trend graph, filters, search, CSV/JSON export & import.
- **GitHub Auto-Save & Sync** — automatically commits completed results (and saved passages) directly to `data/scores.json` via the GitHub Contents API so you can access your history from any device.

## 1. Host on GitHub Pages
1. Push `index.html`, `.nojekyll`, and `data/scores.json` to your `main` branch.
2. On GitHub, open **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select **`main`** and **`/ (root)`**, and click **Save**.
4. Your site will be live at `https://ljaswanthsk.github.io/typetrainer/` (usually within a minute).

## 2. Enable GitHub Auto-Save (Across Devices)
Because GitHub Pages serves static HTML with no server, the browser needs a **fine-grained Personal Access Token** to commit scores to GitHub (the token is stored **only in your browser's `localStorage`** and never placed in the repo).

1. Visit **GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
2. Set **Repository access** to **Only select repositories** and select `typetrainer` (or a separate private repo like `typetrainer-data` if you want private scores).
3. Under **Repository permissions**, set **Contents** to **Read and write**.
4. Generate the token, open the TypeTrainer website, click **Sync** in the top bar, paste your token, and click **Save & Sync**.

Once connected, every completed test is saved locally **and** automatically committed to GitHub. On any other device, open the website and enter the same repo/token to pull and keep syncing your full history. (If the repo is public, other devices can also click **Load public** to view saved scores read-only without a token.)

To clear saved local browser data (name, local scores, drafts, passages, and token), click your name in the top bar and choose **Reset local data**.
