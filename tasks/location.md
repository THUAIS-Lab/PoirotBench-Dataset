# Campus audio

Localize ambient recordings on a university campus.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use one longitude and latitude in decimal degrees (WGS-84) per clip, in that order. Compute the great-circle distance d in metres by the haversine formula with radius 6,371,000 m. The score is `100 × exp(−d / 200)`. An exact location earns 100 and a 200 m error earns about 36.79. Average the three site scores. The example point in the distributed prompt is outside the target sites.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"location/A01","answer":{"lon":116.35,"lat":39.98}}
```

## Evaluation cases

Run `python3 download.py --pack estimation.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| A01 | — | 1 | [Media](../README.md#media-packs) | [EN](../inputs/location/A01/prompt.txt) | [Text](../ground_truth/location/A01/answer.txt) · [JSON](../ground_truth/location/A01/answer.json) | — |
| A02 | — | 1 | [Media](../README.md#media-packs) | [EN](../inputs/location/A02/prompt.txt) | [Text](../ground_truth/location/A02/answer.txt) · [JSON](../ground_truth/location/A02/answer.json) | — |
| A03 | — | 1 | [Media](../README.md#media-packs) | [EN](../inputs/location/A03/prompt.txt) | [Text](../ground_truth/location/A03/answer.txt) · [JSON](../ground_truth/location/A03/answer.json) | — |
