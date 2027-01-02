# G1 ladder incident reconstruction

Can an investigator tell when a robot stepped down a rung and when a limb merely struck the ladder? This is one reconstruction case, XYZ, with three 6.4 s recordings. The target is a list of substantial loads on individual rungs and an account of the return to the floor.

## Blind setup

Give the solver only `inputs/g1_contact_recovery/XYZ/`. It contains the [original prompt](../inputs/g1_contact_recovery/XYZ/prompt.txt), scoring rules, calibration and three pairs of RGB video and LiDAR arrays. [The English translation](../prompts/en/g1_contact_recovery/XYZ.txt) includes the scoring rules. Use one language. Permit local offline analysis. Do not give out this rubric, reference material, the review files or the complete ZIP during a blind trial.

The visual markings identify sides. A camera projection can overlap a rung across a real gap. A ray measures range to the first surface. Neither measurement identifies the contact pair or its load. The solver must decide which changes to investigate. For example, estimate height and orientation from the floor, test marker depth against rung geometry and compare motion on either side of an apparent impact. Timing, support and impulse remain estimates, particularly when multiple links move together.

## Reference

Filter by body region, side and rung. Merge gaps strictly shorter than 80 ms of actual separation. On the 2 ms clock two occupied ticks exactly 80 ms apart are separated by 78 unoccupied milliseconds. Sum every force vector on the rung in the first 200 ms of each episode, multiply by 0.002 s and take the norm. Include J ≥ 12 N·s. Count each occupied tick once for duration even with multiple points. Sustained means at least 40 occupied ticks within that window. The floor fields have separate rules in the prompt. See the reference notes in `ground_truth/g1_contact_recovery/XYZ/evidence.md` in the complete ZIP.

## Automatic scoring

One JSON object must contain X, Y and Z, each with an ordered events array and all six floor and motion fields. The accompanying qualitative investigation is for inspection. It adds no points. A missing submission earns zero. Use empty arrays and null scalar values for an explicit no-answer submission. The CLI rejects malformed files, duplicated keys, missing records, unordered times or invalid field types. Rejected entries receive no score until represented as a valid submission. A withheld answer has zero credit in the fixed denominator.

* On each clip maximize total one-to-one event similarity. Correct rung is worth .15. Correct region is worth .40 and gates side (.20), sustained (.10) and impulse (.15 within max of 4 N·s and 30% of reference impulse). Multiply by 1 for errors ≤80 ms, .5 through 160 ms and 0 beyond. For a null onset this multiplier is zero. The event component is 160 times summed similarity divided by the sum of the two list lengths. The maximum is 80.
* Foot return and pelvis impact each earn 4 points within 80 ms and 2 through 160 ms. Foot identity earns 4 subject to return time error ≤160 ms. Peak region earns 4. Each height change earns 2 within 8 cm and 1 through 16 cm. No points for nulls. Maximum 20.
* Compute the arithmetic mean of the three unrounded clip scores. The single case has weight 1. Its 0–100 score is the task score. The archived A/B/C diagnostics have no weight.

## Reproduce

From the extracted task root use Python 3.10+ with NumPy and SciPy. Original checks used Python 3.13.11, NumPy 2.4.2 and SciPy 1.18.0. Only baseline feature extraction additionally requires OpenCV. No network, MuJoCo or robot assets are needed.

```sh
python3 -B grading/g1_contact_recovery/evidence.py
python3 -B grading/g1_contact_recovery/score.py examples
python3 -B grading/g1_contact_recovery/score.py trials
python3 -B grading/g1_contact_recovery/score.py ground_truth/g1_contact_recovery/XYZ/max_63.json
```

Expect 100 for an exact answer, 80 for only the correct events, 60 for three copies of each correct event plus all floor and motion fields, 20 for only correct floor and motion fields and 0 for an empty prediction with null fields. Use the last command with any solver JSON file to get per-clip scores and matched event indices. The examples work in the review folder. Evidence and trial checks require the complete ZIP.

In the full ZIP, see `grading/g1_contact_recovery/EXPERIMENTS.md`, `THIRD_PARTY_NOTICES.md` and `legacy_v101/README.md` in the same grading directory.
