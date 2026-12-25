# Typing on a desk

Recover text from simulated typing on a bare desk.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Use the final transcription, excluding tags, explanations and field names. Let N be the number of characters in the normalized reference and D the Levenshtein edit distance with unit cost for insertion, deletion or substitution. Each case scores `100 × max(0, 1 − D / N)`. Count Unicode characters, not bytes. A blank transcript earns zero. English reading aids are excluded.

Normalize both strings with Unicode NFKC. Trim leading and trailing whitespace and collapse each internal run of whitespace to one space. Preserve punctuation and case.
 
Use the value of guessed_text. Average within each of the easy, medium and hard levels, then average the three means equally. The five case weights are 1, 1, 2, 1, 1 in file order. This gives the single middle case one third of the task score.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"bare/B01","answer":{"text":"Example input."}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| B01 | easy · en | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/bare/B01.txt) · [中文](../inputs/bare/B01/prompt.txt) | [Text](../ground_truth/bare/B01/answer.txt) · [JSON](../ground_truth/bare/B01/answer.json) | — |
| B02 | easy · en | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/bare/B02.txt) · [中文](../inputs/bare/B02/prompt.txt) | [Text](../ground_truth/bare/B02/answer.txt) · [JSON](../ground_truth/bare/B02/answer.json) | — |
| B03 | medium · zh | 2 | [Media](../README.md#media-packs) | [EN](../prompts/en/bare/B03.txt) · [中文](../inputs/bare/B03/prompt.txt) | [Text](../ground_truth/bare/B03/answer.txt) · [JSON](../ground_truth/bare/B03/answer.json) | — |
| B04 | hard · en | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/bare/B04.txt) · [中文](../inputs/bare/B04/prompt.txt) | [Text](../ground_truth/bare/B04/answer.txt) · [JSON](../ground_truth/bare/B04/answer.json) | — |
| B05 | hard · en | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/bare/B05.txt) · [中文](../inputs/bare/B05/prompt.txt) | [Text](../ground_truth/bare/B05/answer.txt) · [JSON](../ground_truth/bare/B05/answer.json) | — |
