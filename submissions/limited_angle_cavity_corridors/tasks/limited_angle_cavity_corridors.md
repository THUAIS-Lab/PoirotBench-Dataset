# Cavity corridor feasibility from limited-angle X-rays

One case, A01, contains 12 interdependent-to-solve work orders on the same measured cross-section. Tests a combination of inverse reconstruction and geometry-based identification, not recall of a particular model of part.

## Blind evaluation

Provide only the four declared files and `inputs/limited_angle_cavity_corridors/A01/prompt.txt`. Python, numerical/image libraries, and other offline tools are allowed. Do not provide reference or grading directories, source identity, package metadata, or external network access. The prompt is the original English input; only its filename changes in the manifest. In one input-only tool-enabled GPT-6.2 Sol High pilot, the response matched 12 of 12 codes (100/100), using numerics on the provided measurements. This is one observed run, not a model-wide pass rate or claim of benchmark difficulty.

Treat all work orders as independent virtual interventions: a prior channel does not remove material for a later order. The task only asks for the four-way directional code for each order, not cavity mask pixels, gap endpoints, or specific algorithms.

## Independent physical-data check

Reconstruct using exact per-cell ray lengths and zero-order ridge regularization, threshold attenuation, and label each of the named four-connected cavities. Scan along both axes. Each pair of adjacent occupied positions from different named components provides a candidate; use the minimum gap per requested pair and direction. An absent candidate is infeasible, and a finite minimum is feasible at or below the budget.

Compare with the separately published dense reconstruction and segmentation; see the ground-truth evidence. The threshold/penalty audit and multiple independently derived references support the same categorical answer; do not infer uniqueness of all reconstruction pixels. The passing lexical format is independent of which reconstruction yields the correct answer.

## Grading (Python 3.10+; standard library)

Run from the extracted ZIP:

```sh
python3 -B grading/limited_angle_cavity_corridors/score.py
python3 -B grading/limited_angle_cavity_corridors/test_score.py
python3 -B grading/limited_angle_cavity_corridors/score.py responses.jsonl
```

The first command reproduces worked scores 100, 50 and 0; the second runs additional controls. The third command accepts exactly one nonblank UTF-8 JSONL record with `id` equal to `limited_angle_cavity_corridors/A01`, an `answer` equal to the contents of the solver's `answer.json`, and optional `status` (defaults to `ok`).

Each of the twelve whole work-order codes is worth 1/12 of the case score; there is no credit for getting only one direction right. Codes are exact uppercase `N`, `H`, `V`, `B`; no positional matching or numeric tolerance. A missing or invalid individual code earns zero for that order. Unknown work-order keys, an invalid top-level answer structure, duplicate JSON keys, malformed/empty responses, a wrong case ID, or non-`ok` status (including timeout, abstention, invalid) earn zero overall. Compute the exact fraction, multiply by 100, then round once to six decimal places. The single case has weight 1: task score equals case score. The choices and labels in the scoring files are withheld from the solver.
