# Advent of Code

Documentation for the local Advent of Code (`2015–2026+`) Python CLI framework. This setup creates template files inside `aocYYYY/` folders, fetches puzzle inputs when requested, and times parsing and part execution.

## Table of Contents

* [Current Completion](#current-completion)
* [Repository Layout](#repository-layout)
* [Environment Configuration (`.env`)](#environment-configuration-env)
* [WSL2 & VS Code Setup](#wsl2--vs-code-setup)
* [CLI Reference (`day_init.py` & `runner.py`)](#cli-reference-day_initpy--runnerpy)
* [Input Downloader & Automation Rules](#input-downloader--automation-rules)

---

## Current Completion
<!-- ⭐ -->

* **2026:** `2 / 12`

<details>
<summary> Past Years & Archive (2015–2025)</summary>

* **2025:** `0 / 12`
* **2024:** `0 / 25`
* **2023:** `0 / 25`
* **2022:** `0 / 25`
* **2021:** `0 / 25`
* **2020:** `0 / 25`
* **2019:** `0 / 25`
* **2018:** `0 / 25`
* **2017:** `0 / 25`
* **2016:** `0 / 25`
* **2015:** `0 / 25`

</details>

---

## Repository Layout

```text
AdventOfCode/
├── .venv
├── .env
├── .gitignore
├── README.md
├── runner.py      # Executes solutions & measures runtime
├── day_init.py    # Creates day files & optionally downloads input
├── aoc2015/
│   └── ...
└── aoc2026/
    ├── __init__.py
    ├── day01.py
    ├── day01_input.txt
    └── day01_test.txt
```

* **Root scripts (`runner.py`, `day_init.py`):** Resolve paths relative to the repository root and add the root to `sys.path` so they can import `aocYYYY.dayXX` regardless of your current shell directory.
* **Year packages (`aoc2015/`–`aoc2026+/`):** Each year has its own package directory (`__init__.py`) and per-day modules (`day01.py` through `day25.py`) alongside `dayXX_input.txt` and `dayXX_test.txt`.

---

## Virtual Environment Setup (`.venv`)

Create and activate a local `.venv` in the repository root so packages like `z3-solver` and `argcomplete` stay isolated from system Python:

```bash
sudo apt install python3-venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

# to update requirements
pip freeze > requirements.txt
```

---

## Environment Configuration (`.env`)

Create a `.env` file in the root `AdventOfCode/` folder using Unix (`LF`) line endings. Because `.gitignore` excludes `.env`, your credentials stay local to your machine.

```ini
AOC_SESSION=your_session_cookie_value_here
AOC_USER_AGENT=[https://github.com/sestakmichal/AdventOfCode](https://github.com/sestakmichal/AdventOfCode)
```

### Variable Reference

| Variable | Required? | Purpose & Notes |
| :--- | :--- | :--- |
| `AOC_SESSION` | Yes (for `--input`) | Your authenticated `session` cookie from `adventofcode.com`. Advent of Code assigns unique inputs per account, so requests without a valid session cookie fail or return the wrong data. |
| `AOC_USER_AGENT` | Recommended | Identifies your repository or maintainer contact in the HTTP `User-Agent` header so the site maintainer can reach you if a script misbehaves. |

### Obtaining & Rotating `AOC_SESSION`

Browser session cookies expire periodically (often around once a month). If `day_init.py --input` fails with an authentication or HTTP error—especially at the start of a new Advent of Code season—refresh the token:

1. Log in to [adventofcode.com](https://adventofcode.com) in your browser.
2. Open Developer Tools (`F12` or `Ctrl+Shift+I`).
3. Open your browser's cookie store for `adventofcode.com`:
   * **Chromium / Edge / Brave:** `Application` → `Storage` → `Cookies` → `https://adventofcode.com`
   * **Firefox:** `Storage` → `Cookies` → `https://adventofcode.com`
4. Copy the **Value** of the `session` cookie.
5. Set `AOC_SESSION=<value>` in `.env` without wrapping it in `session=` again.

---

## WSL2 & VS Code Setup

### Line Endings & Executable Permissions

Both scripts use `#!/usr/bin/env python3` on line 1. If Windows `CRLF` endings are present, Linux reports `env: $'python3\r': No such file or directory`.

```bash
sed -i 's/\r$//' runner.py day_init.py .env
chmod +x runner.py day_init.py
```

### VS Code Settings

In `.vscode/settings.json`, enforce `LF` line endings and UTF-8 encoding for Python files so new scripts and `.env` files match Linux expectations:

```json
{
  "files.eol": "\n",
  "files.encoding": "utf8",
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true
  }
}
```

---

## CLI Reference (`day_init.py` & `runner.py`)

Both scripts default `--year` to the current calendar year (`datetime.date.today().year`) and support years from `2015` through the current year.

### `day_init.py` — Template & Input Fetcher

Creates `aocYYYY/__init__.py`, `dayXX.py`, `dayXX_input.txt`, and `dayXX_test.txt`. When `--input` is passed, it requests `https://adventofcode.com/{year}/day/{day}/input` first and aborts without creating files if the server returns `404 Not Found` (puzzle not unlocked yet) or another request error.

```bash
# Current year: template Day 1 and download input
./day_init.py 1 --input

# Current year: template Day 1 without downloading input
./day_init.py 1

# Specific year: template Day 5 of 2024 and download input
./day_init.py 5 --year 2024 --input

# Overwrite existing files for a day
./day_init.py 1 --input --force
```

### `runner.py` — Solution Runner & Timer

Imports `aocYYYY.dayXX`, loads `dayXX_test.txt` (when `--test` is passed) or `dayXX_input.txt`, runs `parse_input`, `part1`, and/or `part2`, and prints execution durations in milliseconds via `time.perf_counter()`.

```bash
# Run both parts on real input (default current year)
./runner.py 1

# Run against sample input in day01_test.txt
./runner.py 1 --test

# Run only Part 1 or Part 2
./runner.py 1 --part1
./runner.py 1 --test --part2

# Run a specific year
./runner.py 5 --year 2024
```

---

## Input Downloader & Automation Rules

This script/repo/tool does follow the automation guidelines on the `/r/adventofcode` community wiki ([https://www.reddit.com/r/adventofcode/wiki/faqs/automation](https://www.reddit.com/r/adventofcode/wiki/faqs/automation)). Specifically:

* The `User-Agent` header in `userAgentHeaderFunction()` is set to me since I maintain this tool :)

* **`init_day()`:** Explicitly fetches a fresh copy of `https://adventofcode.com/{year}/day/{day}/input` when you intentionally download it with `--input`.
