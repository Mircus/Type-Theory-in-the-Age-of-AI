# Type Theory in the Age of AI

**Math for the Impatient · Companion workshop**

Start with a claim you think is obvious. Change one assumption and try to break it. In Lab 3 every map is reversible and the triangle still fails. In Lab 5 you can satisfy three conditions on a sorter and still lose data.

## Start in a minute

1. Extract the entire archive into a writable folder.
2. Open [workshop.html](workshop.html) locally with a modern browser. The six labs use JavaScript and work offline. No server, sign-in or package installation is needed.
3. Choose a lab. Predict the result before changing a control. Open **Why does this happen?** after you have a counterexample.

The full Git repository contains the [40-page booklet](Type_Theory_in_the_Age_of_AI_Workshop.pdf) and [editable XeLaTeX source](book/book.tex). The smaller Workshop.zip attachment inside the PDF contains the offline workshop, Python materials and this guide. It omits the booklet, typesetting files and Git history.

## Reading map

| Lab | Booklet | Try this | Python function |
| --- | --- | --- | --- |
| 1 · Transform a process | 7–8, 11 | Find a transformer that breaks the identity law. | `lift` |
| 2 · Count the fibers | 14–16 | Keep ten pairs while destroying all sections. | `family` |
| 3 · Compare two routes | 3, 9, 25, 31 | Repair a translation triangle, then measure its cost. | `transport` |
| 4 · Measure a loop | 26–30 | Make two different windings look the same to a bit. | `winding` |
| 5 · Break a sorter | 34 | Find a minimal failure of a plausible contract. | `audit` |
| 6 · Find a completion | 36–37 | Find three compatible pairs with no single joint repair. | `completions` |

The lab numbers follow the six exercises on page 38. Page 39 supplies short solutions. For a group session use the [60-minute facilitator guide](WORKSHOP.md).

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

The Python checker implements variables, annotated abstraction and application for the simply typed lambda calculus. It checks the composition proof on page 11 and the process transformer on page 38. It does not implement the dependent type theory or HoTT in the later chapters.

The bit and integer experiments calculate consequences of mathematical models developed in the booklet. Testing a finite collection of words cannot prove univalence or the circle theorem. The search for a broken sorter is exhaustive over binary lists through length three. The shortest-length argument for arbitrary ordered alphabets is on page 39.

## Local history

The full repository archive includes the hidden .git directory, branch main and tag v1.0. No remote is configured. Run `git status` and `git log --oneline` to inspect the starting point. To keep your own work separate, use `git switch -c my-workshop` before editing.
