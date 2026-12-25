# Optical gates

This synthetic example illustrates a submission. It is deliberately easy and contributes no points to the benchmark.

## Blind run

Give the solver only the files in `inputs/gates/G01/`. The clock is shared, the cart moves at constant velocity and no tools are required. The requested output is an object with two fields.

## Verification

For each sample at time t in seconds, compute the front position as start_m + velocity_m_s × t from `controller.csv`. A gate is blocked if its position is greater than the rear position and less than or equal to the front position. Verify the trace against all twelve rows. The controller sets direction and speed before the signal is generated.

## Scoring

- Award 40 points when the first gate matches, ignoring case and surrounding whitespace.
- Award 60 points for a finite, nonnegative speed within 0.05 m/s of the reference, including both endpoints.
- Score missing or invalid fields as zero on that component. A timeout, refusal or wholly invalid response earns zero for the case.
- Add the points. The maximum is 100. The task has one case with weight 1, so its score equals the case score.

Use Python 3.10 or later with the standard library. From this example directory, run `python3 -B grading/gates/score.py` to verify the scored examples. To grade a new answer, put one line like the following into `entries.jsonl`.

```json
{"id":"gates/G01","answer":{"first_gate":"A","speed_m_s":2.06}}
```

Run `python3 -B grading/gates/score.py entries.jsonl` from the example directory. This response earns 40 points. The output reports both the case score and the task score. They coincide in this one-case example.
