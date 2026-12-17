# Type Theory in the Age of AI

**Math for the Impatient · Second edition · v2.0**

Two networks both compute the absolute value. Average their weights, and suddenly every answer is zero. What information did you need to keep?

## Start with the experiment

1. Extract the whole archive. Open `workshop.html` in a browser and choose **07 · Merge two models**. The six numbered exercises and the extra model studio run offline.
2. Keep the input at 3. Predict the answer at a 50% mix. Compare **Use slot numbers** with **Align by swapping**. Read pages 22–24.
3. Open [Google Colab](https://colab.research.google.com/), select **File → Upload notebook**, choose `notebooks/02_Alignment.ipynb` and select **Runtime → Run all**. The last cells ask what a model explanation should do when two units tie.

Each notebook runs independently with Python 3. The saved plots and outputs show the initial run. To use a local Jupyter environment, install IPython and Matplotlib. No credentials, external data or cloud drive are needed by the code.

## Find the same idea in four places

The PDF numbers include the cover. Select a title in [workshop.html](workshop.html) if your viewer strips links. Lab numbers 1–6 match page 38. Page 39 gives solutions.

| Pages | Experiment | Notebook | Proof to read |
| --- | --- | --- | --- |
| 3–8 | [1 · Transform a process](workshop.html#lab1) | [01 · Processes](notebooks/01_Processes.ipynb) | Lean `preservesId`, `chain` |
| 9–12 | [2 · Count the fibers](workshop.html#lab2) | [01 · Processes](notebooks/01_Processes.ipynb) | Lean `noSection`, `rightZero`, `castIndex` |
| 13–20, 31 | [3 · Compare two routes](workshop.html#lab3) | [03 · Loops](notebooks/03_Loops.ipynb) | Lean `triangleFails`, Agda `distinct` |
| 21–24 | [7 · Merge two models](workshop.html#lab7) | [02 · Alignment](notebooks/02_Alignment.ipynb) | Agda `pointed`, Lean `noSingleWinner`, `winnersMove` |
| 25–32 | [4 · Measure a loop](workshop.html#lab4) | [03 · Loops](notebooks/03_Loops.ipynb) | Agda `liftTurn`, `noSection`, `square` |
| 33–35 | [5 · Break a sorter](workshop.html#lab5) | [04 · Completion](notebooks/04_Completion.ipynb) | Lean `passesWeak`, `failsLength` |
| 36–37 | [6 · Find a completion](workshop.html#lab6) | [04 · Completion](notebooks/04_Completion.ipynb) | Lean `differentRescues` |

Read the [proof walkthrough](PROOFS.md) alongside [Lean](lean/Workshop.lean) and [Cubical Agda](cubical/Paths.agda). For a group, use the [60-minute workshop](WORKSHOP.md). [Detours.pdf](Detours.pdf) gives six optional illustrated essays on rules, categories, interactions, alternatives, induction and quantifier order.

The full repository includes `Type_Theory_in_the_Age_of_AI_2e.pdf` and the editable source in `book/`. The smaller Workshop.zip attached to the PDF contains the teaching materials, proof sources, notebooks and tests. Only the full download includes the main PDF, typesetting files and Git history.

## Work in Python

Use Python 3.10 or later. Run commands in the top folder with the standard library. On Windows you can replace `python3` with `py -3`.

```sh
python3 -m python.examples
python3 -m python.checker
python3 check.py
```

The first command runs six demonstrations. The second checks two lambda terms and rejects an invalid application. The last runs the reference suite, including tests of the checker.

To practice, edit [python/exercises.py](python/exercises.py). Fill in one function at a time and run its check. An unfinished function deliberately raises a hint.

```sh
python3 check.py 1
python3 check.py all
```

Change 1 to any lab number. The second command tests your six implementations together. [Reference implementations](python/solutions.py) are kept separate. If Node.js is installed, `node tests/workshop.cjs` checks the workshop logic and handlers with a simulated DOM.

## What the experiments establish

The Python checker implements variables, annotated abstraction and application for the simply typed lambda calculus. It checks the composition proof on page 8 and the process transformer on page 38. It does not implement the dependent type theory or HoTT in the later chapters.

The bit and integer experiments calculate consequences of mathematical models developed in the booklet. Testing a finite collection of words cannot prove univalence or the circle theorem. The search for a broken sorter is exhaustive over binary lists through length three. The shortest-length argument for arbitrary ordered alphabets is on page 39.

## Reproduce the checks

Run these optional tests from the top folder. Use a Python virtual environment with `nbformat`, `ipython`, `matplotlib` and `playwright` installed. Install Playwright's Chromium once with `python3 -m playwright install chromium` or set `CHROMIUM` to a local browser executable.

```sh
python3 tests/run_notebooks.py
python3 tests/browser.py
```

The notebook test validates each file and runs all cells with their default inputs. The browser test runs all seven experiments offline at 390 and 1280 pixels. See [PROOFS.md](PROOFS.md) for the separate compiler checks.

## Local history

The full download includes a hidden .git directory, branch main and tags v1.0 and v2.0. No remote is configured. Try `git diff --stat v1.0 v2.0` to inspect the changes and `git switch -c my-workshop` to keep your own experiments separate.
