# Hand shadows

Identify the poem from moving hand shadows.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Grade the identity of the poem. Map an unambiguous citation, translated title or correctly identified lines to the canonical Chinese title before scoring. A title may appear with book-title marks. A fragment shared by several poems is insufficient. Award 100 for the correct poem and 0 otherwise. The reference supplies author and title. Verbatim transcription accuracy is outside this metric. Each of the four poems appears twice, with character-by-character and natural typing. Average the eight conditions equally. Test each condition independently.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"shadow/H01A","answer":{"title":"示例诗名"}}
```

## Evaluation cases

Run `python3 download.py --pack identification.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| H01A | character | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H01A.txt) · [中文](../inputs/shadow/H01A/prompt.txt) | [Text](../ground_truth/shadow/H01A/answer.txt) · [JSON](../ground_truth/shadow/H01A/answer.json) | — |
| H01B | natural | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H01B.txt) · [中文](../inputs/shadow/H01B/prompt.txt) | [Text](../ground_truth/shadow/H01B/answer.txt) · [JSON](../ground_truth/shadow/H01B/answer.json) | — |
| H02A | character | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H02A.txt) · [中文](../inputs/shadow/H02A/prompt.txt) | [Text](../ground_truth/shadow/H02A/answer.txt) · [JSON](../ground_truth/shadow/H02A/answer.json) | — |
| H02B | natural | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H02B.txt) · [中文](../inputs/shadow/H02B/prompt.txt) | [Text](../ground_truth/shadow/H02B/answer.txt) · [JSON](../ground_truth/shadow/H02B/answer.json) | — |
| H03A | character | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H03A.txt) · [中文](../inputs/shadow/H03A/prompt.txt) | [Text](../ground_truth/shadow/H03A/answer.txt) · [JSON](../ground_truth/shadow/H03A/answer.json) | — |
| H03B | natural | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H03B.txt) · [中文](../inputs/shadow/H03B/prompt.txt) | [Text](../ground_truth/shadow/H03B/answer.txt) · [JSON](../ground_truth/shadow/H03B/answer.json) | — |
| H04A | character | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H04A.txt) · [中文](../inputs/shadow/H04A/prompt.txt) | [Text](../ground_truth/shadow/H04A/answer.txt) · [JSON](../ground_truth/shadow/H04A/answer.json) | — |
| H04B | natural | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/shadow/H04B.txt) · [中文](../inputs/shadow/H04B/prompt.txt) | [Text](../ground_truth/shadow/H04B/answer.txt) · [JSON](../ground_truth/shadow/H04B/answer.json) | — |
