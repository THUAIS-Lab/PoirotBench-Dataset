# Torn page

Recover the layout of a torn sheet, group its seams and order the original tears.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Human review and event matching

## Scoring

### Layout and transcription · 10 points

A reviewer aligns the entire reconstruction to the portrait A4 reference. Check each supplied anchor against the 1050 × 1485 reference sheet. Count a piece only if it uses the source pixels exactly once, its anchor is within 5% of the page diagonal and the orientation error is at most 15°. Use the shortest angular difference. Review the ten lines in their original order against `original.png`. Ignore layout spaces. Case, symbols and punctuation matter. Any incorrect or missing character makes that line incorrect. The image decides unclear handwriting.

Enter the two counts in `placed` and `lines`. Points = `10 × (2 × placed / 26 + lines / 10) / 3`.

### Seam groups · 10 points

Represent each original tear by the set of unordered piece pairs along it. Exclude point contacts, deduplicate within groups and remove the 14 alternatives at the seven ambiguous junctions listed in `ignore_pairs`. This leaves 53 definite contacts. Match exact sets one-to-one, ignoring time and order. Points = `10 × matched groups / 25`.

### Chronology · 80 points

Use one array slot for each step T01 through T25. Insert null for a missing step. A step is correct only if the group at that index matches exactly and both times are within 0.50 s of the reference. For a tear with several sounds use the first onset and the last offset. Null times cannot pass this test.

Count the 24 adjacent pairs of steps, awarding credit only if both steps are correct. Points = `80 × correct adjacent pairs / 24`. Add all three components without intermediate rounding. A swap of two neighboring interior steps can cost three pairs while preserving the full grouping score. The [review worksheet](../worksheets/paper.csv) covers placement and lines. The script checks groups and chronology.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"paper/P01","answer":{"placed":17,"lines":4,"events":[{"pairs":["01-02","02-04"],"start_s":3.0,"end_s":5.5},null]}}
```

## Evaluation cases

Run `python3 download.py --pack reconstruction_02.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| P01 | — | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/paper/P01.txt) · [中文](../inputs/paper/P01/prompt.txt) | [Text](../ground_truth/paper/P01/answer.txt) · [JSON](../ground_truth/paper/P01/answer.json) | [events](../ground_truth/paper/P01/events.csv) · `layout.png` · `original.png` · `piece_ids.jpg` · [pieces](../ground_truth/paper/P01/pieces.csv) · [text_reference](../ground_truth/paper/P01/text_reference.txt) |
