# Egg matching

Identify one egg among thirty from partial views.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

Number the eggs 1 to 30 from left to right across six columns, starting with the top row. Use a single integer. Each exact choice earns 100, any other choice earns zero. Average the one video and three still-image cases equally. In each folder, image 1 is the gallery. Images 2 and higher are query views.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"eggs/E01","answer":{"id":4}}
```

## Evaluation cases

Run `python3 download.py --pack identification.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| E01 | video | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/eggs/E01.txt) · [中文](../inputs/eggs/E01/prompt.txt) | [Text](../ground_truth/eggs/E01/answer.txt) · [JSON](../ground_truth/eggs/E01/answer.json) | `target.jpg` |
| E02 | photo | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/eggs/E02.txt) · [中文](../inputs/eggs/E02/prompt.txt) | [Text](../ground_truth/eggs/E02/answer.txt) · [JSON](../ground_truth/eggs/E02/answer.json) | `target.jpg` |
| E03 | photo | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/eggs/E03.txt) · [中文](../inputs/eggs/E03/prompt.txt) | [Text](../ground_truth/eggs/E03/answer.txt) · [JSON](../ground_truth/eggs/E03/answer.json) | `target.jpg` |
| E04 | photo | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/eggs/E04.txt) · [中文](../inputs/eggs/E04/prompt.txt) | [Text](../ground_truth/eggs/E04/answer.txt) · [JSON](../ground_truth/eggs/E04/answer.json) | `target.jpg` |
