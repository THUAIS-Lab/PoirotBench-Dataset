# Pixelated text

Transcribe the pixelated portion of a handwritten page.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use the final transcription, excluding tags, explanations and field names. Let N be the number of characters in the normalized reference and D the Levenshtein edit distance with unit cost for insertion, deletion or substitution. Each case scores `100 × max(0, 1 − D / N)`. Count Unicode characters, not bytes. A blank transcript earns zero. English reading aids are excluded.

Extract the body of the answer tags when present. Convert CRLF and CR to LF and strip only outer whitespace. Preserve internal line breaks, spaces, case, punctuation and original spelling. A response made entirely of placeholders receives zero.

Score the covered lines only. Three pages each appear at three block widths (5, 10 and 15 px). Average the nine scores equally. See [page credits](../ground_truth/letter/credits.md).

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"letter/L02-05","answer":{"text":"first line\nsecond line"}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| L02-05 | 5px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L02-05/prompt.txt) | [Text](../ground_truth/letter/L02-05/answer.txt) · [JSON](../ground_truth/letter/L02-05/answer.json) | — |
| L02-10 | 10px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L02-10/prompt.txt) | [Text](../ground_truth/letter/L02-10/answer.txt) · [JSON](../ground_truth/letter/L02-10/answer.json) | — |
| L02-15 | 15px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L02-15/prompt.txt) | [Text](../ground_truth/letter/L02-15/answer.txt) · [JSON](../ground_truth/letter/L02-15/answer.json) | — |
| L05-05 | 5px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L05-05/prompt.txt) | [Text](../ground_truth/letter/L05-05/answer.txt) · [JSON](../ground_truth/letter/L05-05/answer.json) | — |
| L05-10 | 10px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L05-10/prompt.txt) | [Text](../ground_truth/letter/L05-10/answer.txt) · [JSON](../ground_truth/letter/L05-10/answer.json) | — |
| L05-15 | 15px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L05-15/prompt.txt) | [Text](../ground_truth/letter/L05-15/answer.txt) · [JSON](../ground_truth/letter/L05-15/answer.json) | — |
| L09-05 | 5px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L09-05/prompt.txt) | [Text](../ground_truth/letter/L09-05/answer.txt) · [JSON](../ground_truth/letter/L09-05/answer.json) | — |
| L09-10 | 10px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L09-10/prompt.txt) | [Text](../ground_truth/letter/L09-10/answer.txt) · [JSON](../ground_truth/letter/L09-10/answer.json) | — |
| L09-15 | 15px | 1 | [Media](../README.md#media-packs) | [EN](../inputs/letter/L09-15/prompt.txt) | [Text](../ground_truth/letter/L09-15/answer.txt) · [JSON](../ground_truth/letter/L09-15/answer.json) | — |
