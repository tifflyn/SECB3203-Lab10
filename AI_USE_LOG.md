# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 10
- Student name: Tey Xin Yi
- Matric no: A24CS0201
- Group ID: n/a
- AI level: 1
- Tools cited: Google DeepMind (2026). Antigravity (Gemini). Retrieved 27 December 2026 from https://antigravity.google

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 2026-12-26 22:10
- Tool: Google DeepMind (2026). Antigravity (Gemini). Retrieved 26 December 2026 from https://antigravity.google
- Purpose: explain
- Prompt: @[SECB3203_lab10_student.docx] guide me to complete all the tasks, give me all the important syntax to complete all the tasks
- Output: Explained the Matplotlib object-oriented Axes pattern, key syntax for T1–T5 (`ax.hist`, `ax.scatter` with `df.groupby`, `ax.bar` with `set_ylim(bottom=0)`, `Path.mkdir` + `savefig`, `Agg` backend, Axes inspection in pytest), and Q&A concepts.
- Verified by: Ran `python -m pytest` and `ruff check src`, and checked against the Lab 10 brief and starter files.
- My change: Implemented the four functions in `src/plots.py` myself using the syntax guide, removed tutorial comments, and tested against `test_visible.py`.
- Used in: `src/plots.py` (`plot_gc_histogram`, `plot_group_scatter`, `plot_qc_counts`, `save_figure`)

## Entry 2

- Date: 2026-12-26 23:06
- Tool: Google DeepMind (2026). Antigravity (Gemini). Retrieved 26 December 2026 from https://antigravity.google
- Purpose: review
- Prompt: help me check whether my make_figures,py is corrrect
- Output: Pointed out that `make_figures.py` only generated `gc_hist.png` and was missing `group_scatter.png` and `qc_counts.png`, leaving unused imports, and flagged long inline comments in `src/plots.py`.
- Verified by: Re-read the T5 instructions in the brief and ran `ruff check src`.
- My change: Cleaned up inline comments in `src/plots.py` and prepared to add the remaining two figures in `src/make_figures.py`.
- Used in: `src/make_figures.py`, `src/plots.py`

## Entry 3

- Date: 2026-12-26 23:11
- Tool: Google DeepMind (2026). Antigravity (Gemini). Retrieved 26 December 2026 from https://antigravity.google
- Purpose: hint
- Prompt: guide me step by step on how to complete the make_figures.py
- Output: Outlined the step-by-step structure for wrapping figure generation in `main()`, adding the `group_scatter.png` and `qc_counts.png` figure blocks at 150 dpi, and calling `main()` under `if __name__ == "__main__":`.
- Verified by: Checked the generated figures in `results/` and ran `ruff check src`.
- My change: Wrote `main()` and added the two missing figure blocks in `src/make_figures.py`.
- Used in: `src/make_figures.py` (`main`)

## Entry 4

- Date: 2026-12-26 23:35
- Tool: Google DeepMind (2026). Antigravity (Gemini). Retrieved 26 December 2026 from https://antigravity.google
- Purpose: debug
- Prompt: after i run python src/make_figures.py, why is there no figures yet in the results file
- Output: Identified that `if __name__ == "__main__": main()` was indented inside `def main():`, so `main()` was never executed.
- Verified by: Unindented the block, re-ran `python src/make_figures.py`, and confirmed all three PNG files appeared in `results/`.
- My change: Fixed the indentation of `if __name__ == "__main__":` in `src/make_figures.py`.
- Used in: `src/make_figures.py`

## Entry 5

- Date: 2026-12-26 23:38
- Tool: Google DeepMind (2026). Antigravity (Gemini). Retrieved 26 December 2026 from https://antigravity.google
- Purpose: review
- Prompt: help me check are there any more mistakes in the python codes
- Output: Ran `ruff check src` and reported two formatting/lint issues (`RUF100` unused `# noqa: E402` in `make_figures.py` and `I001` import spacing in `plots.py`), and reminded me to create `tests/test_lab10_plots.py`.
- Verified by: Fixed both issues and re-ran `ruff check src` until it reported no errors.
- My change: Removed the unused `# noqa: E402` in `src/make_figures.py` and added the blank line between imports in `src/plots.py`.
- Used in: `src/make_figures.py`, `src/plots.py`

## Entry 6

- Date: 2026-12-27 11:50
- Tool: Google DeepMind (2026). Antigravity (Gemini). Retrieved 27 December 2026 from https://antigravity.google
- Purpose: review
- Prompt: help me check is my own test correct test_lab10_ploty/py
- Output: Found three bugs in my test file: `before` was recorded before `plt.subplots()` in `test_no_extra_figure`, the third test lacked the `test_` prefix, and `values` held an `Axes` object instead of the input list.
- Verified by: Fixed the three tests and ran `python -m pytest -v`.
- My change: Renamed the third test to `test_histogram_value_counted`, stored the input list in `values`, and cleaned up unused imports.
- Used in: `tests/test_lab10_plots.py`

## Entry 7

- Date: 2026-12-27 11:58
- Tool: Google DeepMind (2026). Antigravity (Gemini). Retrieved 27 December 2026 from https://antigravity.google
- Purpose: review
- Prompt: right now help me check are my tests correct, i only want to fulfill the requirement of task 5, i have removed the excess import
- Output: Pointed out that `test_no_extra_figure()` was missing the `plt.subplots()` and `plot_gc_histogram()` calls after editing, and flagged an unused `pandas` import and unused `fig` variable.
- Verified by: Updated `test_no_extra_figure()`, removed `import pandas as pd`, and ran `python -m pytest -v`.
- My change: Restored `plt.subplots()` and `plot_gc_histogram(...)` inside `test_no_extra_figure()` in the proper order and replaced `fig` with `_`.
- Used in: `tests/test_lab10_plots.py`

