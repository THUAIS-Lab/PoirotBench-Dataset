# Room in a bottle

Identify reflected objects and recover their relative layout in a 3D scene.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Human review

## Scoring

Use the `room.jpg` and [20-item checklist](../ground_truth/reflection/R01/answer.txt). Review each check independently, giving five points for a clear match and zero for missing, contradictory or speculative evidence.

- R1–R4 (20 points) require a frame and a checkable patch **on the bottle**. Direct views of the room cannot establish a reflection.
- M1–M8 (40 points) require the corresponding objects in the final model. Separate table groups must be distinguishable. The central white disk is excluded from the count of freestanding round tables.
- S1–S8 (40 points) require the specified spatial relations in the final model. For adjacency, the top-down edge-to-edge gap cannot exceed a chair-seat width.

Simplified geometry is acceptable if category and placement are clear. Use the report to identify modeled objects. There is no metric scale or absolute bearing test. Mark the [review sheet](../worksheets/reflection.csv) and enter only the IDs that passed. Score = `5 × number of passed checks`.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"reflection/R01","answer":{"passed":["R2","M3","S7"]}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| R01 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/reflection/R01.txt) · [中文](../inputs/reflection/R01/prompt.txt) | [Text](../ground_truth/reflection/R01/answer.txt) · [JSON](../ground_truth/reflection/R01/answer.json) | [checks](../ground_truth/reflection/R01/checks.csv) · [instructions-zh](../ground_truth/reflection/R01/instructions-zh.txt) · `room.jpg` |
