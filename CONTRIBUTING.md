# Contributing to Type Theory in the Age of AI

A reader should be able to try your idea and explain what changed. A smaller counterexample, a clearer explanation or a proof with fewer assumptions can be as valuable as a new lab.

## Report a problem with the book

[Open an issue](https://github.com/Mircus/Type-Theory-in-the-Age-of-AI/issues/new) with the edition, printed page number, exact claim and proposed correction. If the difficulty is a missing step, say where you got stuck. A diagram or two lines of arithmetic are welcome.

For example, here is a question that can be checked directly.

> **Second edition, page 34 · What does “same elements” mean?**
>
> The lists [0, 0, 1] and [0, 1, 1] have the same length and the same set of entries. The second is sorted. Yet one zero has disappeared. Could the exercise ask explicitly which test detects the change in multiplicity?

Keep the current booklet as the only PDF in the repository. Leave its cover and published file unchanged in workshop pull requests. Send proposed editorial changes through issues so they can be considered together for the next edition. Keep publishing sources, drafts and generated build files out of the repository.

## Propose an experiment or proof

1. For a new lab, dependency or change in mathematical assumptions, describe the idea in an issue first. Small corrections can go straight into a pull request.
2. Fork the repository, create a branch from `main` and keep the change focused on one question.
3. Name the relevant page, lab or declaration. Introduce any new notation. Give the reader a prediction to make, an action to take and a way to interpret the result.
4. Distinguish a numerical observation, an exhaustive finite search, a proof sketch and a machine-checked theorem. State the domain, assumptions and limits. Avoid proof holes, new postulates and hidden dependencies.
5. Keep the browser workshop usable offline. Each notebook should run from a fresh session with no private data, credentials or manually prepared files. Include only materials you have the right to share and credit sources.
6. Update the [reading map](README.md#read-experiment-check), [proof notes](PROOFS.md) or [teaching guide](WORKSHOP.md) when the corresponding examples change.

## Check the part you changed

Run commands from the repository root. Use `py -3` in place of `python` on Windows if needed. Contributors only need the tools for the parts they touch.

| Change | How to check it |
| --- | --- |
| Text or links | Preview the Markdown, follow links and check printed page numbers against the current PDF. |
| Python exercises or checker | Run `python check.py` with Python 3.10 or newer. Add a regression case for a bug fix. Keep the starter exercises unfinished and solutions separate. |
| Browser workshop | Run `node tests/workshop.cjs`. Open the extracted `workshop.html` offline and test the affected controls on a narrow and a wide screen. |
| Notebooks | Restart the kernel and run all cells. Check plots, assertions and saved outputs. Run `python tests/run_notebooks.py` using `nbformat`, `ipython` and `matplotlib`. |
| Lean | Run `lean lean/Workshop.lean` with the pinned toolchain. Inspect any changes to the printed axiom dependencies. |
| Cubical Agda | Follow the [version and include-path instructions](PROOFS.md). Check `Paths.agda` in safe mode. |

For the automated browser check, install Playwright in a Python environment, run `python -m playwright install chromium` and then `python tests/browser.py`. You can instead set `CHROMIUM` to an existing Chromium executable.

## Open the pull request

Use a short title that describes the change. Include the following in the description.

- **Reader question** — Which page or example does this improve?
- **Change** — What can a reader now see, run or prove?
- **Evidence** — Give a small example and list the checks you ran, their results and any checks you skipped.
- **Limits** — Which assumptions matter? What remains open?

For a visual change include a screenshot. For a proof change point to the declaration. For a counterexample give the smallest input you found.
