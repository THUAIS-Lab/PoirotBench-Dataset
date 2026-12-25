# Traffic

Recreate passing vehicles from stereo sound and a still photograph.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Human review

## Scoring

The solver receives a photograph and the stereo recording. Keep each reference movie hidden. A reviewer aligns both videos at time zero and, for every real vehicle, records first appearance, approach and exit. Use the same set of entrance and exit labels for both videos.

A pair is valid if first appearances differ by at most 1.00 s **and** both approach and exit match. Match each real and simulated vehicle at most once. When several pairings are possible, choose a largest valid one-to-one matching. Class is diagnostic only. Surplus predictions carry no separate penalty.

- A recording scores `100 × matched / observed`. Observed counts in order are 10, 7, 22 and 21.
- The task scores `100 × total matched / 60`. Weigh recording scores by their observed counts.

The reference movies establish trajectories. The source provided counts without a per-vehicle event log. Fill in the 60 blank rows of [the review worksheet](../worksheets/traffic.csv) before counting accepted matches. The grader takes the reviewed count for each recording.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"traffic/T01","answer":{"matched":4}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| T01 | easy | 10 | [Media](../README.md#media-packs) | [EN](../prompts/en/traffic/T01.txt) · [中文](../inputs/traffic/T01/prompt.txt) | [Text](../ground_truth/traffic/T01/answer.txt) · [JSON](../ground_truth/traffic/T01/answer.json) | `scene.mp4` |
| T02 | easy | 7 | [Media](../README.md#media-packs) | [EN](../prompts/en/traffic/T02.txt) · [中文](../inputs/traffic/T02/prompt.txt) | [Text](../ground_truth/traffic/T02/answer.txt) · [JSON](../ground_truth/traffic/T02/answer.json) | `scene.mp4` |
| T03 | medium | 22 | [Media](../README.md#media-packs) | [EN](../prompts/en/traffic/T03.txt) · [中文](../inputs/traffic/T03/prompt.txt) | [Text](../ground_truth/traffic/T03/answer.txt) · [JSON](../ground_truth/traffic/T03/answer.json) | `scene.mp4` |
| T04 | hard | 21 | [Media](../README.md#media-packs) | [EN](../prompts/en/traffic/T04.txt) · [中文](../inputs/traffic/T04/prompt.txt) | [Text](../ground_truth/traffic/T04/answer.txt) · [JSON](../ground_truth/traffic/T04/answer.json) | `scene.mp4` |
