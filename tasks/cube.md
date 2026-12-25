# Cube turns from sound

Recover one complete PLL move sequence from three audible repetitions.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Take the first final sequence for one repetition. Normalize prime marks, double turns, punctuation, whitespace and equivalent wide turns such as Rw and r. Strip whole-cube x, y and z rotations only at the two ends. Internal rotations and turn order remain significant. The grader expects expanded standard notation.

Award 100 for an exact token match and 0 otherwise. Identifying the PLL or obtaining an equivalent final permutation alone earns no sequence credit. Average the ten recordings equally. The [source index](../ground_truth/cube/sources.csv) links each recording to its demonstration and interval.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"cube/P01","answer":{"moves":"R U R' U'"}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| P01 | hard | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P01.txt) · [中文](../inputs/cube/P01/prompt.txt) | [Text](../ground_truth/cube/P01/answer.txt) · [JSON](../ground_truth/cube/P01/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P02 | medium | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P02.txt) · [中文](../inputs/cube/P02/prompt.txt) | [Text](../ground_truth/cube/P02/answer.txt) · [JSON](../ground_truth/cube/P02/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P03 | medium | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P03.txt) · [中文](../inputs/cube/P03/prompt.txt) | [Text](../ground_truth/cube/P03/answer.txt) · [JSON](../ground_truth/cube/P03/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P04 | easy | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P04.txt) · [中文](../inputs/cube/P04/prompt.txt) | [Text](../ground_truth/cube/P04/answer.txt) · [JSON](../ground_truth/cube/P04/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P05 | hard | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P05.txt) · [中文](../inputs/cube/P05/prompt.txt) | [Text](../ground_truth/cube/P05/answer.txt) · [JSON](../ground_truth/cube/P05/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P06 | hard | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P06.txt) · [中文](../inputs/cube/P06/prompt.txt) | [Text](../ground_truth/cube/P06/answer.txt) · [JSON](../ground_truth/cube/P06/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P07 | medium | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P07.txt) · [中文](../inputs/cube/P07/prompt.txt) | [Text](../ground_truth/cube/P07/answer.txt) · [JSON](../ground_truth/cube/P07/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P08 | medium | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P08.txt) · [中文](../inputs/cube/P08/prompt.txt) | [Text](../ground_truth/cube/P08/answer.txt) · [JSON](../ground_truth/cube/P08/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P09 | hard | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P09.txt) · [中文](../inputs/cube/P09/prompt.txt) | [Text](../ground_truth/cube/P09/answer.txt) · [JSON](../ground_truth/cube/P09/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
| P10 | easy | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cube/P10.txt) · [中文](../inputs/cube/P10/prompt.txt) | [Text](../ground_truth/cube/P10/answer.txt) · [JSON](../ground_truth/cube/P10/answer.json) | `proof.mp4` · `repetitions.jpg` · `turns.jpg` |
