# Silent yangqin

Identify music from silent video of a Chinese hammered dulcimer.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Take only the first-choice title. Use the canonical label or a listed alias after normalizing case, punctuation and spacing. A reviewer may map an unambiguous translation to its title. A correct title earns 100 and any other answer earns 0. Justification and alternative titles carry no points. Average the three clips equally. The last is the 60-second overhead take.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"yangqin/Y01","answer":{"title":"Example title"}}
```

## Evaluation cases

Run `python3 download.py --pack identification.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| Y01 | easy | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/yangqin/Y01.txt) · [中文](../inputs/yangqin/Y01/prompt.txt) | [Text](../ground_truth/yangqin/Y01/answer.txt) · [JSON](../ground_truth/yangqin/Y01/answer.json) | — |
| Y02 | medium | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/yangqin/Y02.txt) · [中文](../inputs/yangqin/Y02/prompt.txt) | [Text](../ground_truth/yangqin/Y02/answer.txt) · [JSON](../ground_truth/yangqin/Y02/answer.json) | — |
| Y03B | hard | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/yangqin/Y03B.txt) · [中文](../inputs/yangqin/Y03B/prompt.txt) | [Text](../ground_truth/yangqin/Y03B/answer.txt) · [JSON](../ground_truth/yangqin/Y03B/answer.json) | — |
