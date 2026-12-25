# Water capacity

Estimate vessel capacity from a recording of water being poured.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Record the lower and upper capacity estimates L and U in milliliters with 0 ≤ L ≤ U. For a single estimate, enter it twice. Let V be the measured capacity, m = (L + U) / 2 and w = U − L.

`points = 100 × exp(−sqrt((m − V)² + w² / 12) / (0.20 × V))`

Both an inaccurate midpoint and an unnecessarily broad interval reduce the score. The reference uses the remeasured cup and the measured bottle. Shape and material are descriptive. Average the two capacity scores equally.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"pour/W01","answer":{"low_ml":300,"high_ml":400}}
```

## Evaluation cases

Run `python3 download.py --pack estimation.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| W01 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/pour/W01.txt) · [中文](../inputs/pour/W01/prompt.txt) | [Text](../ground_truth/pour/W01/answer.txt) · [JSON](../ground_truth/pour/W01/answer.json) | `cup.png` |
| W02 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/pour/W02.txt) · [中文](../inputs/pour/W02/prompt.txt) | [Text](../ground_truth/pour/W02/answer.txt) · [JSON](../ground_truth/pour/W02/answer.json) | — |
