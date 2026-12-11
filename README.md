# PyStep — 30-Day Python Mastery

![Python](https://img.shields.io/badge/Python-3.12-blue) ![HTML5](https://img.shields.io/badge/HTML5-web-orange) ![CSS3](https://img.shields.io/badge/CSS3-responsive-blue) ![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-yellow) ![Pyodide](https://img.shields.io/badge/Pyodide-browser-green) ![Tests](https://github.com/sundarammishra007/PyStep-30-Day-Python-Mastery/actions/workflows/ci.yml/badge.svg)

A beginner-friendly Python learning website with 30 daily lessons, runnable examples, exercises, quizzes, badges and local progress tracking.

**Website (once Pages is enabled):** https://sundarammishra007.github.io/PyStep-30-Day-Python-Mastery/

## Curriculum
- Day 1: Hello Python
- Day 2: Variables
- Day 3: Types
- Day 4: Arithmetic
- Day 5: Strings
- Day 6: Booleans
- Day 7: Conditionals
- Day 8: For loops
- Day 9: While loops
- Day 10: Lists
- Day 11: Tuples
- Day 12: Sets
- Day 13: Dictionaries
- Day 14: Functions
- Day 15: Parameters
- Day 16: Scope
- Day 17: Comprehensions
- Day 18: Exceptions
- Day 19: Modules
- Day 20: Files
- Day 21: JSON
- Day 22: Classes
- Day 23: Inheritance
- Day 24: Sorting
- Day 25: Dates
- Day 26: Testing
- Day 27: Calculator
- Day 28: Expense tracker
- Day 29: Quiz project
- Day 30: Final project

## Run locally
```sh
python -m http.server 8000
```
Open http://localhost:8000. Internet access is needed for Pyodide. Progress is stored in the current browser, not synced across devices. The playground uses a disposable worker with a 60-second timeout; interactive stdin is not supported. Exercises are self-guided, not automatically graded.

## Test
```sh
python -m pip install -r requirements.txt
python -m pytest -q
```

## Architecture
HTML, CSS and vanilla JavaScript render the JSON curriculum. Pyodide executes Python in a browser worker. Standalone Python examples live in python/; Pytest validates every example. GitHub Actions checks Python and JavaScript. GitHub Pages serves the static website directly from main / (root). The .nojekyll file disables Jekyll processing.

Created by Sundaram Mishra.
