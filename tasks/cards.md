# Dealt hands

Recover the two hidden hands after a cut-and-deal sequence.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

The second hand is nearer the camera and the third is farther away. Enter up to 18 distinct cards per hand. Use the rank (A, 2–10, J, Q, K) followed by the suit (S, H, C, D). Use JOKER for the hidden joker. Omit unknown cards. A predicted card may appear only once across both hands.

Let H₂ and H₃ be the two reference sets and P₂ and P₃ the proposed sets. The score is `100 × (|H₂ ∩ P₂| + |H₃ ∩ P₃|) / 36`. Swapping two correctly identified cards across hands costs two assignments. The prompt asks for order as well. Only membership was graded consistently across the four configurations.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"cards/C01","answer":{"hand_2":["2S","JH"],"hand_3":["AD"]}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| C01 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/cards/C01.txt) · [中文](../inputs/cards/C01/prompt.txt) | [Text](../ground_truth/cards/C01/answer.txt) · [JSON](../ground_truth/cards/C01/answer.json) | `deal.mov` |
