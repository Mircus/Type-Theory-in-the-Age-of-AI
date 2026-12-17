# Read a proof by breaking it

The two source files are short enough to read without installing anything. Search for a declaration by name, cover its last line and predict what belongs there. If you run the experiments, edit a copy.

## 1 · Why does zero care which side it is on?

**Pages 8–12 · notebook 01 · [lean/Workshop.lean](lean/Workshop.lean)**

From the repository root run the following with [Lean 4.19.0](https://github.com/leanprover/lean4/releases/tag/v4.19.0). The lean-toolchain file selects this version for elan users. The module uses Lean core alone.

    lean lean/Workshop.lean

Read `chain` as a tiny pipeline. Its input goes to f, then g. Now look at `preservesId`. The process type alone lets you build the transformer. Which extra premise gets you the identity law?

`plus` opens its first argument. For `plus 0 n` the checker sees the first clause immediately. For `plus n 0` it must wait to discover the constructor of n. Replace the entire proof of `rightZero`, including the induction block, with this line.

    theorem rightZero (n : Nat) : plus n 0 = n := rfl

Lean reports a type mismatch. Restore the induction. In the successor case the smaller equality becomes the needed larger one by applying the same constructor to both sides. Now `castIndex` can move an index between the two finite types.

Read the lines printed by `#print axioms`. In this version `twice` uses function extensionality and reports `Quot.sound`. The other three queried statements report no axioms. The two evaluations print 3 and the empty list.

## 2 · Watch an identification do work

**Pages 18–21 · notebook 02 · [cubical/Paths.agda](cubical/Paths.agda)**

Use [Agda 2.8.0](https://github.com/agda/agda/releases/tag/v2.8.0) and unpack the [Cubical library v0.9](https://github.com/agda/cubical/archive/refs/tags/v0.9.zip) outside the repository. Keep the library's .agda-lib file. Replace the second include path with the folder containing that file and the Cubical directory. The first check may take a few minutes while Agda checks imports.

    cd cubical
    agda -i . -i /absolute/path/to/cubical-0.9 Paths.agda

The file enables safe Cubical Agda. `swap` turns a Boolean equivalence into a path from Bool to itself. `probe` carries false along a path. It returns false along `refl` and true along `swap`. If these paths were equal, applying the probe would identify false with true. This contradiction is `distinct`.

Change `swap = ua notEquiv` to `swap = refl`. Recheck. The first broken proof is `moves`. Agda now needs false to be true. Restore the original line. At the end of the file, `pointed` moves both the underlying type and the marked element. Ask which coordinate you would have to freeze to make this impossible.

## 3 · Every fiber has a bit. Why can't I pick one?

**Pages 25–32 · notebook 03 · same Agda file**

`Circle` has a point and a loop. The family `cover` puts a two-element type at the point and uses the swap along the loop. `liftTurn` checks a single trip. `turnIsNotStill` distinguishes that loop from the constant one.

Suppose s picks an element everywhere. Evaluate it on the moving point of the loop. This gives `along`, a path whose type changes during the trip. The function `fromPathP` compares its endpoints after transport. Now `impossible` has only two cases to check. Both fail because neither bit survives the swap unchanged.

Try filling in the four edges of `square` on paper. Substitute i = 0 and i = 1, then j = 0 and j = 1. All four restrictions come from one expression. Compare page 32.

## 4 · What does a checked result buy us?

* **Pages 22–24.** Lean's `swapUnits` proves a sum of two integer-valued functions survives exchanging them. At a tie, `noSingleWinner` rules out every choice of a single label that obeys the swap law. `winnersMove` checks the repaired specification on every integer pair, and `bothAtTie` shows both labels win at a tie. Page 23 computes the real-valued midpoint algebraically. Notebook 02 explores the example numerically. None of these finds an alignment for arbitrary trained models.
* **Pages 26–30.** Agda checks the twisted cover and its obstruction. The classification of all circle loops by integers remains a proof sketch in the book. The finite experiments explore its consequences.
* **Pages 33–34.** Lean's `sameProof` uses proof irrelevance for ordinary equality in Prop. The two distinct paths in the Agda example live in a different theory. Lean's `passesWeak` proves the empty output is always ordered. `failsLength` shows why that specification needs work.
* **Pages 36–37.** In `differentRescues` each pair of zero commitments can be rescued by changing the remaining bit. The last conjunct rules out keeping all three. Notebook 04 asks which changes a repair policy actually permits.

The external compilers and the Cubical library are separate downloads. The browser workshop and saved notebook outputs are available offline.
