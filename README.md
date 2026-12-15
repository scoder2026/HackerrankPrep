# HackerRank Prep — Study Toolkit

A self-contained study and practice system for HackerRank assessments, covering Python 3, MS SQL/MySQL, algorithm patterns, basic reasoning, and prompt engineering.

---

## What's in this folder

| File | What it does |
|---|---|
| `cheatsheet.py` | The master reference — all content lives here as commented Python |
| `cheatsheet.html` | The interactive study tool — open this in a browser |
| `generate_html.py` | Script that builds `cheatsheet.html` from `cheatsheet.py` |
| `practice_problems.py` | Practice questions for each section (used by the generator) |

---

## How to use the cheatsheet

Open `cheatsheet.html` in any browser — no internet required for the reference, no server needed.

### Navigation
- The **left sidebar** lists every section grouped by topic (Python, SQL, Patterns, etc.)
- Click any item to jump directly to that section
- The sidebar highlights the section you're currently reading as you scroll

### Search
- Type anything in the search box at the top of the sidebar
- Sections that don't match fade away — matching ones stay visible
- Works on both section titles and code content
- Clear the box to see everything again

### Collapse / Expand
- Click a **section header** to collapse it (fold it away)
- Click again to expand it
- Use **Collapse All** / **Expand All** at the top to manage everything at once
- Your collapsed/expanded state is saved — it persists when you close and reopen the browser tab

### Copy code
- Every code block has a **Copy** button in the top-right corner
- Click it to copy the code to your clipboard

---

## How to use Practice mode

Sections that have practice problems show a **▶ Practice** button below the section header.

1. Click **▶ Practice** to open the practice panel (the reference code stays visible above it)
2. Read the problem prompt
3. Write or edit the code in the work area
4. Click **▶ Run** to execute your code
   - Green = correct, shows your output
   - Red = not quite, shows your output and the expected answer side by side
   - Orange = a Python error, shows the error message so you know what went wrong
5. Stuck? Click **Hint** for a nudge
6. Click **Next →** to cycle to the next problem for that section
7. Click **▶ Practice** again to close the panel

### Practice mode needs internet (one time)
The first time you click **▶ Run**, the browser loads a Python runtime (~10MB from a CDN). This takes a few seconds but only happens once per session — after that, Run is instant.

SQL and algorithm sections use **multiple-choice** questions instead of code execution — click an option to see if you're right, with an explanation.

---

## Adding or editing practice problems

Open `practice_problems.py`. Each section has a list of problems under its section ID key.

**Code problem format** (Python sections):
```python
{
  "type": "code",
  "q": "The question shown to the user.",
  "starter": "# pre-filled code in the work area",
  "expected": "exact expected stdout output",
  "hint": "One-line hint shown when they click Hint"
}
```

**Multiple choice format** (SQL / algorithm sections):
```python
{
  "type": "mc",
  "q": "The question.",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "correct": 0,  # index of the correct option (0-based)
  "hint": "One-line hint",
  "explanation": "Shown after they answer — explains why it's correct"
}
```

After making any changes to `practice_problems.py` or `cheatsheet.py`, regenerate the HTML:

```bash
python3 generate_html.py
```

Then refresh the browser tab.

---

## Adding new content to the cheatsheet

All content lives in `cheatsheet.py`. It uses a simple format:

```python
# -------------------------------------------------------------
# YOUR SECTION TITLE
# -------------------------------------------------------------
# your content here (Python code or commented SQL)
```

After adding content, run:

```bash
python3 generate_html.py
```

The new section will appear automatically in both the sidebar and the main view.
