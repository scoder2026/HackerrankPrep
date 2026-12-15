# Design Note — HackerRank Prep Toolkit

**Audience:** anyone opening this repo for the first time — a reviewer, a collaborator, or a future me.
For day-to-day usage steps, see [README.md](README.md). This note explains *why* it is built the way it is.

---

## 1. What this is

A single-page, offline-friendly study tool for HackerRank-style assessments. It covers:

- Python 3 basics and common algorithm patterns
- SQL (MySQL syntax, with a MS SQL vs MySQL comparison)
- Basic reasoning (Big-O)
- Prompt engineering

The output is one file, `cheatsheet.html`. You open it in a browser, and it gives you a searchable, collapsible reference with built-in practice problems.

## 2. The core idea: write notes as plain text, generate the app

Authoring is separate from presentation.

```
cheatsheet.py ───────┐
                     ├──►  generate_html.py  ──►  cheatsheet.html
practice_problems.py ┘      (parse + render)       (self-contained)
```

| File | Role |
|---|---|
| `cheatsheet.py` | **Source of truth for content.** A commented Python file. Real Python sections are runnable. SQL and prose sections are written as `#` comments. |
| `practice_problems.py` | **Source of truth for exercises.** A single `PROBLEMS` dict keyed by section ID. |
| `generate_html.py` | **Build step.** Parses the cheatsheet, attaches practice problems, and writes the HTML. |
| `cheatsheet.html` | **Generated artifact.** Committed so it can be opened without building. Don't hand-edit it, because the next build overwrites it. |
| `practice.py` | Scratch file for trying out a HackerRank-style problem. It is not part of the build. |

**Why this design?** Notes are much easier to write and review as plain text than as HTML. Keeping the notes in `.py` also means the examples can be run and checked in any editor. The HTML is just a view.

## 3. How the generator works (`generate_html.py`)

1. **Parse** (`parse`). It scans `cheatsheet.py` line by line, using the banner comments as structure:
   - `# ====…` banners mark a **chapter**, such as "MYSQL CHEAT SHEET".
   - `# ----…` banners mark a **section**. The title is the line between two dashed rules, and the body is everything up to the next banner.
2. **Categorize** (`get_cat`). The chapter and section titles are matched to a category (python, patterns, sql, mysql, reasoning, prompts). The category controls the sidebar grouping and colour. The `PYTHON_BASICS` list decides which Python sections count as "basics" and which as "patterns".
3. **Clean the body** (`process_body`). SQL and MySQL sections are written as comments, so the leading `# ` is stripped to show real SQL.
4. **Make IDs** (`make_id`). The title is lower-cased and slugified, for example `FOR LOOPS` becomes `for-loops`. **This slug is the join key**: if a slug matches a key in `PROBLEMS`, that section gets a Practice button.
5. **Render** (`render_section`, `render_toc`, `build`). It emits one self-contained HTML file. CSS, JavaScript and the problems (as JSON) are all inlined, so there is no server and no asset folder.

## 4. How the front end behaves (all inline JS in the generated page)

- **Sidebar and scroll highlighting** show which section you are reading.
- **Search** filters sections by title and code content.
- **Collapse and expand** state is saved in `localStorage` (key `cs`), so it survives a reload.
- **Copy buttons** sit on every code block.
- **Practice panel** works in two modes:
  - `"type": "code"` problems run in the browser using **Pyodide** (Python compiled to WebAssembly). The runtime is loaded from the jsDelivr CDN on first Run, about 10 MB, and cached for the session. Your code's stdout is compared to the problem's `expected` string. Green means a match, red shows a side-by-side diff, and orange shows a Python error.
  - `"type": "mc"` (multiple-choice) problems are checked instantly against the `correct` index and show an `explanation`. They are used for SQL and algorithm topics, where running code in the browser isn't practical.

## 5. How it was built

It was built incrementally over several short sessions, with AI assistance from Claude Code, starting from a plain-text cheatsheet:

1. Write the content in `cheatsheet.py`, with banner comments as structure.
2. Add `generate_html.py` to turn it into a navigable page.
3. Add search, collapse and copy.
4. Add `practice_problems.py` and the Pyodide-based Run button.
5. Add multiple-choice problems for SQL and patterns.

Because the git history starts at a single "Initial commit", this sequence comes from the structure of the code rather than from commits.

## 6. Key decisions and alternatives considered

| Decision | Alternative | Why this one |
|---|---|---|
| Generate a static HTML file | A web framework (Flask, React) | No install, no server, works offline, and can be shared by sending one file. |
| Plain-text source + a regex-style parser | Markdown or YAML for content | The content is already code. Banner comments keep it valid Python, so any editor can run or lint it. |
| Pyodide in the browser | A local Python backend, or an online judge API | No backend to run or secure. The cost is one CDN download on first use. |
| Exact stdout match for grading | Unit tests or fuzzy matching | It is simple and mirrors how HackerRank compares output. The cost is that stray whitespace or `print` differences count as wrong. |
| Multiple choice for SQL | An in-browser SQL engine | Much lighter. A SQLite/WASM engine would add weight and would not match MySQL/MS SQL syntax anyway. |
| Commit the generated HTML | Ignore it and require a build | Anyone can open the tool straight after cloning. |

## 7. Known limitations

- The first **Run** needs internet (Pyodide CDN). Everything else works offline.
- Grading is an **exact output match**, so it is strict about formatting.
- Section titles are the join key. **Renaming a title in `cheatsheet.py` changes its slug and silently detaches its practice problems** unless you update the matching key in `practice_problems.py`.
- Practice coverage is uneven. Some sections have 3 problems, others have 1, and many have none.
- No automated tests. `python3 generate_html.py` printing `Written N sections` is the only built-in check.

## 8. Extending it

- **New content:** add a banner-delimited section to `cheatsheet.py` (see the README).
- **New practice:** add a list under the section's slug in `practice_problems.py` (formats in the README).
- **Rebuild:**
  ```bash
  python3 generate_html.py
  ```
  Then refresh `cheatsheet.html` in the browser.

Requirements: Python 3 with the standard library only. No packages are needed.
