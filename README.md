# Type Theory in the Age of AI

<p align="center">
  <a href="Type_Theory_in_the_Age_of_AI_2e.pdf"><img src="assets/cover.jpg" width="224" alt="Cover of Type Theory in the Age of AI, second edition. A figure climbs a staircase that loops through a twisted ribbon."></a>
</p>

<p align="center"><strong>Math for the Impatient</strong> · Second edition · 40 illustrated pages</p>

<p align="center">
  <a href="Type_Theory_in_the_Age_of_AI_2e.pdf"><strong>Read the book</strong></a> ·
  <a href="https://colab.research.google.com/github/Mircus/Type-Theory-in-the-Age-of-AI/blob/main/notebooks/02_Alignment.ipynb">Try the model experiment</a> ·
  <a href="https://github.com/Mircus/Type-Theory-in-the-Age-of-AI/archive/refs/heads/main.zip">Download the workshop</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

**Two neural networks agree on every possible input. Can you safely average their weights?**

Both networks compute the absolute value of a number. Give them 3 and each returns 3. Average their weights and the new network returns zero. Give it any other number and it still returns zero.

The two networks list their hidden units in opposite orders. Exchange the units in one network before averaging and the absolute value function comes back. The predictions told us that the models agreed. To combine them, we needed to know **which part of one corresponded to which part of the other**.

That distinction is the starting point of this book.

## From processes to paths

What does a type tell you about a process? What can you do with a proof that two processes agree? And if there are several ways to identify two things, can the choice change what happens next?

The first chapters build small machines out of terms. You can feed one machine to another, ask for an output whose type depends on the input, or use a proof to move a value where it is needed.

On page 13 the picture changes. In **homotopy type theory (HoTT)** a type can be read as a space, its terms as points and an identification as a path. Carry a bit around a loop and it can come back flipped. Now try to choose one bit consistently everywhere. The obstruction you meet on page 25 is closely related to the problem of asking an AI system to single out one of two perfectly interchangeable units.

## Why this matters for AI

Ask an AI assistant for a program that sorts a list. If you require only that the result be in nondecreasing order, the assistant can return an empty list every time and prove it has met the specification. Page 34 shows what to ask for instead. The type you choose determines which mistakes a checker can catch.

The last example turns to collaboration. Three agents make commitments. Every pair can be extended to a valid answer. Can all three be kept? On pages 36–37 the familiar instruction “merge their work” becomes a precise mathematical question.

**Who this is for.** Readers who know basic logic and a little category theory. No topology, machine learning or proof assistant experience is assumed. You can read the whole book without installing anything.

## Try one idea in five minutes

1. Read **pages 22–24**. Predict the result of averaging the weights at input 3.
2. [Open the notebook in Google Colab](https://colab.research.google.com/github/Mircus/Type-Theory-in-the-Age-of-AI/blob/main/notebooks/02_Alignment.ipynb) and choose **Runtime → Run all**. Compare the two curves at a mixing weight of 0.5.
3. Make the two hidden units tie. If you exchange their names, which unit should the explanation highlight? Compare “first wins” with “return all winners”.

**Prefer to work offline?** [Download the ZIP](https://github.com/Mircus/Type-Theory-in-the-Age-of-AI/archive/refs/heads/main.zip), extract it and open `workshop.html` in your browser. Select **07 · Merge two models**. At a 50% mix, switch from **Use slot numbers** to **Align by swapping**. All seven experiments run locally.

## Read, experiment, check

The six numbered labs follow the questions on page 38. Page 39 gives short answers. The seventh experiment revisits the neural networks. Each notebook includes saved results and runs independently.

| Book pages | Question | Offline lab | Notebook | Run |
| --- | --- | --- | --- | --- |
| 3–12 | When does a process preserve a law? What happens when a choice is missing? | 01–02 | [Processes](notebooks/01_Processes.ipynb) | [Colab](https://colab.research.google.com/github/Mircus/Type-Theory-in-the-Age-of-AI/blob/main/notebooks/01_Processes.ipynb) |
| 13–21, 25–32 | Can two paths with the same endpoints carry a bit to different answers? | 03–04 | [Loops](notebooks/03_Loops.ipynb) | [Colab](https://colab.research.google.com/github/Mircus/Type-Theory-in-the-Age-of-AI/blob/main/notebooks/03_Loops.ipynb) |
| 22–24 | Which explanations survive a change of names? | 07 | [Alignment](notebooks/02_Alignment.ipynb) | [Colab](https://colab.research.google.com/github/Mircus/Type-Theory-in-the-Age-of-AI/blob/main/notebooks/02_Alignment.ipynb) |
| 33–37 | Can a checked program lose data? Can three local successes conflict? | 05–06 | [Completion](notebooks/04_Completion.ipynb) | [Colab](https://colab.research.google.com/github/Mircus/Type-Theory-in-the-Age-of-AI/blob/main/notebooks/04_Completion.ipynb) |

### Follow a proof

- **[Lean 4](lean/Workshop.lean)** · Find `noSingleWinner` and `winnersMove`. The first proof rules out a single winner that respects a swap at a tie. The second checks why returning the set of winners works.
- **[Cubical Agda](cubical/Paths.agda)** · Follow `swap`, `liftTurn` and `noSection` from a path between types to a family over the circle with no consistent global choice.
- **[Proof walkthrough](PROOFS.md)** · Break a proof on purpose and see where the checker objects. Includes the compiler versions and setup instructions. The full calculation of the circle’s loop space on page 28 remains a proof sketch.

### Write a term or teach a session

[Python exercises](python/exercises.py) come with a [small type checker](python/checker.py) and [separate solutions](python/solutions.py). From the repository root, use Python 3.10 or later. On Windows, `py -3` also works.

```sh
python -m python.examples
python -m python.checker
python check.py
```

The last command tests the reference answers. To work through the exercises, implement the first function and run `python check.py 1`. Use `python check.py all` once you have finished all six.

For a group, the [one-hour workshop guide](WORKSHOP.md) includes paired predictions, counterexamples and an optional half hour on paths and coherent choices.

## Contribute

A useful contribution can be as small as a three-element list that breaks a proposed theorem.

- **Found an error?** [Open an issue](https://github.com/Mircus/Type-Theory-in-the-Age-of-AI/issues/new) with the page or lab, the claim and a correction or counterexample.
- **Adding an experiment?** Connect it to a page, ask the reader to predict something and include a reproducible check. Say exactly what the experiment establishes.
- **Submitting a pull request?** Keep it focused, run the relevant checks and report their results. Leave the published PDF and cover unchanged. Book corrections go through issues.

See [Contributing](CONTRIBUTING.md) for the submission checklist, test commands and an example of a useful report.
