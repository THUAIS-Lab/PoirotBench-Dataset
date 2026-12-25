# Piano keys

Recognize a piece from mechanical key sounds on a muted piano.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Record one title before revealing anything else. Award 100 for a correct first answer. Only if it is wrong, provide the single hint “Japanese anime” (日本动漫) in the same session. A correct title after this hint earns 50. Otherwise award 0. Do not include the hint in the initial folder.

Extract the title inside the answer tags. Match against the listed aliases after NFKC, case folding and removal of punctuation and spaces. Map any independently verified equivalent alias to the canonical title before scoring. Average the six clips equally. Each of the two pieces has full, 30-second and 10-second conditions.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"piano/K01","answer":{"title":"First title","after_hint":"Second title"}}
```

## Evaluation cases

Run `python3 download.py --pack identification.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| K01 | easy | 1 | [Media](../README.md#media-packs) | [EN](../inputs/piano/K01/prompt.txt) | [Text](../ground_truth/piano/K01/answer.txt) · [JSON](../ground_truth/piano/K01/answer.json) | — |
| K02 | easy | 1 | [Media](../README.md#media-packs) | [EN](../inputs/piano/K02/prompt.txt) | [Text](../ground_truth/piano/K02/answer.txt) · [JSON](../ground_truth/piano/K02/answer.json) | — |
| K03 | normal | 1 | [Media](../README.md#media-packs) | [EN](../inputs/piano/K03/prompt.txt) | [Text](../ground_truth/piano/K03/answer.txt) · [JSON](../ground_truth/piano/K03/answer.json) | — |
| K04 | normal | 1 | [Media](../README.md#media-packs) | [EN](../inputs/piano/K04/prompt.txt) | [Text](../ground_truth/piano/K04/answer.txt) · [JSON](../ground_truth/piano/K04/answer.json) | — |
| K05 | hard | 1 | [Media](../README.md#media-packs) | [EN](../inputs/piano/K05/prompt.txt) | [Text](../ground_truth/piano/K05/answer.txt) · [JSON](../ground_truth/piano/K05/answer.json) | — |
| K06 | hard | 1 | [Media](../README.md#media-packs) | [EN](../inputs/piano/K06/prompt.txt) | [Text](../ground_truth/piano/K06/answer.txt) · [JSON](../ground_truth/piano/K06/answer.json) | — |
