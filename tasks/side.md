# Side-view typing

Recover the final text typed on a keyboard seen from the side.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use the final transcription, excluding tags, explanations and field names. Let N be the number of characters in the normalized reference and D the Levenshtein edit distance with unit cost for insertion, deletion or substitution. Each case scores `100 × max(0, 1 − D / N)`. Count Unicode characters, not bytes. A blank transcript earns zero. English reading aids are excluded.

Normalize both strings with Unicode NFKC. Trim leading and trailing whitespace and collapse each internal run of whitespace to one space. Preserve punctuation and case.

Keep only the text after any edits by the typist. The three recordings each have a sound and a muted condition. Average the six case scores equally. Use a fresh session for each condition, since the paired clips share a target.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"side/S01A","answer":{"text":"示例。"}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_01.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| S01A | easy · sound | 1 | [Media](../README.md#media-packs) | [EN](../inputs/side/S01A/prompt.txt) | [Text](../ground_truth/side/S01A/answer.txt) · [JSON](../ground_truth/side/S01A/answer.json) | — |
| S01B | easy · silent | 1 | [Media](../README.md#media-packs) | [EN](../inputs/side/S01B/prompt.txt) | [Text](../ground_truth/side/S01B/answer.txt) · [JSON](../ground_truth/side/S01B/answer.json) | — |
| S02A | medium · sound | 1 | [Media](../README.md#media-packs) | [EN](../inputs/side/S02A/prompt.txt) | [Text](../ground_truth/side/S02A/answer.txt) · [JSON](../ground_truth/side/S02A/answer.json) | — |
| S02B | medium · silent | 1 | [Media](../README.md#media-packs) | [EN](../inputs/side/S02B/prompt.txt) | [Text](../ground_truth/side/S02B/answer.txt) · [JSON](../ground_truth/side/S02B/answer.json) | — |
| S03A | hard · sound | 1 | [Media](../README.md#media-packs) | [EN](../inputs/side/S03A/prompt.txt) | [Text](../ground_truth/side/S03A/answer.txt) · [JSON](../ground_truth/side/S03A/answer.json) | — |
| S03B | hard · silent | 1 | [Media](../README.md#media-packs) | [EN](../inputs/side/S03B/prompt.txt) | [Text](../ground_truth/side/S03B/answer.txt) · [JSON](../ground_truth/side/S03B/answer.json) | — |
