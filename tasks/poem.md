# Typed poems

Identify classical Chinese poetry from keystroke sounds.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Grade the identity of the poem. Map an unambiguous citation, translated title or correctly identified lines to the canonical Chinese title before scoring. A title may appear with book-title marks. A fragment shared by several poems is insufficient. Award 100 for the correct poem and 0 otherwise. The reference supplies author and title. Verbatim transcription accuracy is outside this metric. Average all four audio clips equally.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"poem/K01","answer":{"title":"示例诗名"}}
```

## Evaluation cases

Run `python3 download.py --pack identification.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| K01 | pinyin | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/poem/K01.txt) · [中文](../inputs/poem/K01/prompt.txt) | [Text](../ground_truth/poem/K01/answer.txt) · [JSON](../ground_truth/poem/K01/answer.json) | — |
| K02 | pinyin | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/poem/K02.txt) · [中文](../inputs/poem/K02/prompt.txt) | [Text](../ground_truth/poem/K02/answer.txt) · [JSON](../ground_truth/poem/K02/answer.json) | — |
| K03 | pinyin | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/poem/K03.txt) · [中文](../inputs/poem/K03/prompt.txt) | [Text](../ground_truth/poem/K03/answer.txt) · [JSON](../ground_truth/poem/K03/answer.json) | — |
| K04 | pinyin | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/poem/K04.txt) · [中文](../inputs/poem/K04/prompt.txt) | [Text](../ground_truth/poem/K04/answer.txt) · [JSON](../ground_truth/poem/K04/answer.json) | — |
