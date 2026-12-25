# Lipreading

Transcribe Mandarin speech from silent facial movements.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use the final transcription, excluding tags, explanations and field names. Let N be the number of characters in the normalized reference and D the Levenshtein edit distance with unit cost for insertion, deletion or substitution. Each case scores `100 × max(0, 1 − D / N)`. Count Unicode characters, not bytes. A blank transcript earns zero. English reading aids are excluded.

Remove all whitespace and characters in Unicode punctuation categories before counting. Keep fillers, repetitions and lexical errors. Average the three clip scores equally. The original clips with audio are for checking the transcripts.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"lips/L01","answer":{"text":"示例文本"}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| L01 | easy | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/lips/L01.txt) · [中文](../inputs/lips/L01/prompt.txt) | [Text](../ground_truth/lips/L01/answer.txt) · [JSON](../ground_truth/lips/L01/answer.json) | `with_audio.mp4` |
| L02 | medium | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/lips/L02.txt) · [中文](../inputs/lips/L02/prompt.txt) | [Text](../ground_truth/lips/L02/answer.txt) · [JSON](../ground_truth/lips/L02/answer.json) | `with_audio.mp4` |
| L03 | hard | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/lips/L03.txt) · [中文](../inputs/lips/L03/prompt.txt) | [Text](../ground_truth/lips/L03/answer.txt) · [JSON](../ground_truth/lips/L03/answer.json) | `with_audio.mp4` |
