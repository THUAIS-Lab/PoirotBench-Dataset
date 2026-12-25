# Person search

Locate the described person within a video.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Human review

## Scoring

Inspect each timestamp and marked frame against the prompt and the organizer's time interval. The time interval helps locate the scene. A time with no identifiable selection is insufficient. Count distinct candidate people and decide whether the target is among them. No personal name is required. Use the [review sheet](../worksheets/person.csv).

If the correct person is among n candidates, award `100 / n`. Otherwise award zero, including an empty selection. Average the three clips equally. Enter the count and the reviewer’s Boolean verdict.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"person/P01","answer":{"candidates":2,"hit":true}}
```

## Evaluation cases

Video withheld to protect the identifiable people shown in the footage. The prompt, reference interval and original scores remain available.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| P01 | easy | 1 | [Withheld](../inputs/person/P01/README.md) | [EN](../prompts/en/person/P01.txt) · [中文](../inputs/person/P01/prompt.txt) | [Text](../ground_truth/person/P01/answer.txt) · [JSON](../ground_truth/person/P01/answer.json) | — |
| P02 | medium | 1 | [Withheld](../inputs/person/P02/README.md) | [EN](../prompts/en/person/P02.txt) · [中文](../inputs/person/P02/prompt.txt) | [Text](../ground_truth/person/P02/answer.txt) · [JSON](../ground_truth/person/P02/answer.json) | — |
| P03 | hard | 1 | [Withheld](../inputs/person/P03/README.md) | [EN](../prompts/en/person/P03.txt) · [中文](../inputs/person/P03/prompt.txt) | [Text](../ground_truth/person/P03/answer.txt) · [JSON](../ground_truth/person/P03/answer.json) | — |
