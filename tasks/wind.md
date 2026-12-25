# Wind force

Estimate wind force from visible motion.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use the integer Beaufort grade for each clip. A correct grade earns 100, any other grade earns 0. Use the supplied reference grade corresponding to each recorded speed. No adjacent-grade tolerance is used. The station CSV files provide supporting readings. The four cases are weighted equally.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"wind/W01","answer":{"grade":3}}
```

## Evaluation cases

Run `python3 download.py --pack estimation.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| W01 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/wind/W01.txt) · [中文](../inputs/wind/W01/prompt.txt) | [Text](../ground_truth/wind/W01/answer.txt) · [JSON](../ground_truth/wind/W01/answer.json) | [station](../ground_truth/wind/W01/station.csv) |
| W02 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/wind/W02.txt) · [中文](../inputs/wind/W02/prompt.txt) | [Text](../ground_truth/wind/W02/answer.txt) · [JSON](../ground_truth/wind/W02/answer.json) | [station](../ground_truth/wind/W02/station.csv) |
| W03 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/wind/W03.txt) · [中文](../inputs/wind/W03/prompt.txt) | [Text](../ground_truth/wind/W03/answer.txt) · [JSON](../ground_truth/wind/W03/answer.json) | [station](../ground_truth/wind/W03/station.csv) |
| W04 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/wind/W04.txt) · [中文](../inputs/wind/W04/prompt.txt) | [Text](../ground_truth/wind/W04/answer.txt) · [JSON](../ground_truth/wind/W04/answer.json) | [station](../ground_truth/wind/W04/station.csv) |
