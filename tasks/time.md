# Time of day

Estimate local time from a panoramic recording.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use a single local time in Beijing, UTC+08:00. Convert HH:MM to minutes after midnight. For an explicit range use its midpoint before scoring. For no specific time record an empty answer. Let d be the absolute difference in minutes and e = min(d, 1440 − d).

`points = 100 × max(0, 1 − e / 120)`

A one-hour error earns 50 points. At or beyond two hours the score is zero. Average the three clip scores equally.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"time/T01","answer":{"local_time":"09:40"}}
```

## Evaluation cases

Run `python3 download.py --pack estimation.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| T01 | easy | 1 | [Media](../README.md#media-packs) | [EN](../inputs/time/T01/prompt.txt) | [Text](../ground_truth/time/T01/answer.txt) · [JSON](../ground_truth/time/T01/answer.json) | — |
| T02 | normal | 1 | [Media](../README.md#media-packs) | [EN](../inputs/time/T02/prompt.txt) | [Text](../ground_truth/time/T02/answer.txt) · [JSON](../ground_truth/time/T02/answer.json) | — |
| T03 | hard | 1 | [Media](../README.md#media-packs) | [EN](../inputs/time/T03/prompt.txt) | [Text](../ground_truth/time/T03/answer.txt) · [JSON](../ground_truth/time/T03/answer.json) | — |
