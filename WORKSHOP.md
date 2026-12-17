# A 60-minute workshop

Give each pair the booklet and workshop.html. One person makes a prediction, the other tries to refute it. Switch roles after each experiment. Have each pair record an input, their predicted observation, the actual observation and one sentence explaining the difference.

## 0–5 minutes · The two machines

Read page 3. Ask whether copying a bit and flipping it twice are the same process. Record separate votes for equality of outputs and equality of cost. Keep both questions visible.

## 5–13 minutes · Build a process from processes

In Lab 1 leave the middle map at identity. Make the outside maps both flips, then replace one by identity. Which input witnesses failure? Now run the Python checker. In a copy of the transformer swap the inner g for f. Predict the type error before running it.

**Debrief.** A term can have the desired arrow type and still violate an extra law. A mismatch between A and B is caught before running the process. Preservation of identity needs an additional argument.

## 13–21 minutes · Sections

Reproduce the four fibers from page 10. Predict both counts when you change the sizes to 0, 3, 3, 4. Then try the empty list of fibers in Python. Ask someone to draw the unique section over an empty base.

**Debrief.** A missing choice over a required input is fatal. When there are no required inputs, the empty assignment already does the job.

## 21–26 minutes · Coherence and cost

In Lab 3 start with three swaps. Follow channel zero from A to C by both routes. Repair only the direct edge. Are the results equal? Are the costs equal? Compare the answers with the opening vote.

**Debrief.** Invertibility checks one map. Agreement compares two composites. The input, allowed observations and evidence all matter.

## 26–36 minutes · A merger that destroys both models

Read page 22. Give the two readers different jobs. One computes the average of the predictions at x = 3, the other computes the prediction of the average weights. Compare answers. Use the model studio to repair the second operation. Which permutation did you use?

Now ask both readers to choose a single winner of a tie, then exchange the names on the units. Read page 24. The same input would need to give a different single answer. Try returning the set of winners. Notebook 02 tests both conventions.

**Debrief.** Identical predictions can hide which unit corresponds to which. A request to merge or explain the models brings that distinction back. Ask what one would have to measure to justify an approximate match in a real network.

## 36–44 minutes · Winding

In Lab 4 try the constant loop, two positive turns and two negative turns. Record the level, the parity and the number of steps. Find a pair with equal signed winding but different step counts. Then find equal parity with different winding.

**Debrief.** The empty word and +− have the same winding but different lengths. The empty word and ++ have equal parity but different winding. Ask what the second half of the argument on page 28 proves that these traces cannot.

## 44–51 minutes · Audit a generated specification

Give one team the role of writing a sorting contract. The other team must meet it with as little work as possible. Let the first contract require only ordered output. Add length and support, then use the search in Lab 5. Explain why no shorter failure is possible.

**Debrief.** A sorted permutation keeps all multiplicities. Even that condition leaves room to reorder tied records when sorting by a key. Ask which original information stability would need.

## 51–58 minutes · Commitments

In Lab 6 fix 000. Write one legal completion per pair of contributors. Ask which single completion works for all of them. Free the third choice and compare 00? with 11?.

**Debrief.** Each pair has a witness, but those witnesses disagree. In a real collaborative task ask which commitments are fixed, which may change and who chooses the common continuation.

## 58–60 minutes · Exit question

Name one pair of constructions that agree under your original observation. Exhibit a richer observation separating them. Is your new distinction useful, and what evidence would a checker need?

## Optional second session · 30 minutes

* **0–10** · In notebook 03 run the seam experiment with 001 and 011. Change the names in just one chart. Predict which individual labels change and whether the number of global choices changes. Compare the odd case to page 25.
* **10–20** · Read `noSection` in [Paths.agda](cubical/Paths.agda) together. One person argues for choosing false at the base point. The other traces this choice around the loop. Switch roles and try true. Use [PROOFS.md](PROOFS.md) to change the twist and rerun the checker.
* **20–30** · In notebook 04 compare the three partial repairs of 000. Make a distinction between a missing choice at one point, choices that cannot survive a loop, and incompatible restrictions. For a proposed AI workflow, write down which of these failures its tests could detect.
