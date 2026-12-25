# Driving route

Identify the roads traveled from steering and dashboard footage.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use the two road names confirmed by the driver. A reviewer can map unambiguous translations to the reference Chinese names. Enter up to two distinct names. Award 50 points per distinct correct road, regardless of order. General area, turn pattern and approximate endpoints alone earn no credit. The route drawing is illustrative. No GPS polyline is scored.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"wheel/W01","answer":{"roads":["示例路"]}}
```

## Evaluation cases

Run `python3 download.py --pack identification.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| W01 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/wheel/W01.txt) · [中文](../inputs/wheel/W01/prompt.txt) | [Text](../ground_truth/wheel/W01/answer.txt) · [JSON](../ground_truth/wheel/W01/answer.json) | `route.png` |
