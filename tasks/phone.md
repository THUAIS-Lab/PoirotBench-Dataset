# Hidden keypad

Read an eleven-digit sequence from a staged dialing video.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Compare positions from left to right without realigning or deleting digits. Preserve leading zeros. Use a string with exactly 11 positions, with ? in every unknown position. Score = `100 × correct positions / 11`.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"phone/D01","answer":{"digits":"1???5??????"}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| D01 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/phone/D01.txt) · [中文](../inputs/phone/D01/prompt.txt) | [Text](../ground_truth/phone/D01/answer.txt) · [JSON](../ground_truth/phone/D01/answer.json) | `reference.jpg` |
