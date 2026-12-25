# Scoring PoirotBench

Use this document with the [case index](cases.csv) and [individual rubrics](README.md#task-index). Results are on a 0–100 scale. The first release covers the tasks in the current evaluation. An additional condition counts only if it belongs to the scored set.

## Coverage

All 87 case records contribute to the published scores. The three person-search videos are withheld for privacy. A rerun using the 84 public inputs can cover 21 complete tasks. Leave the three withheld cases out of the submission. The evaluator will return per-task results and `overall: null`. Withheld media never count as failed attempts. The `baselines` command checks the published figures independently of the media files.

## Three levels of aggregation

1. **Case.** Apply the task rubric. A binary item scores 100 or 0. A proportion p scores 100p. The torn page, room reconstruction and loudspeaker rubrics already add up to 100.
2. **Task.** For case scores sᵢ and weights wᵢ, compute `sum(wᵢ × sᵢ) / sum(wᵢ)`. Weights are in the manifest. Traffic uses the number of reference vehicles per clip (10, 7, 22, 21). Desk typing uses 1, 1, 2, 1, 1 to give each difficulty a third of the weight. All other tasks weight their cases equally.
3. **Overall.** Each task contributes one equal vote. Average all task scores in this release. The three category means are descriptive. Averaging the three means with equal weights, or pooling all cases, changes the metric.

A traffic score of 28/60 becomes 46.67. A review that passes 14 of 20 room checks gives 70.00. A torn page with 26 placements, three exact lines, 24 complete groups and 11 correct adjacent pairs scores 53.93. Each of these values contributes one task to the overall mean.

## From a response to a score

Keep each run isolated, including clips sharing a reference. Follow the output instructions in the prompt. A human or a deterministic parser should extract the requested fields **after** the run. For each configuration, make one UTF-8 JSONL file with one object per case. The examples in [the rubrics](tasks/) are format illustrations. They are not additional instructions for the solver.

```jsonl
{"id":"eggs/E02","answer":{"id":4}}
{"id":"time/T01","answer":{"local_time":"09:15"}}
{"id":"paper/P01","status":"timeout"}
{"id":"wheel/W01","status":"abstention"}
```

Run `python3 poirot.py score /path/to/entries.jsonl`. The output includes per-case diagnostics, means for fully submitted tasks and an overall mean only when all 87 entries are accounted for. Missing rows stay missing. Use an explicit status of `timeout`, `abstention`, `empty` or `invalid` to record a reviewed zero. The scorer rejects duplicate or unknown IDs and malformed fields. It does not infer refusal from free text. The first valid final answer is used, with a separate assisted answer only where the prompt protocol allows one.

For 78 cases the scoring formula works directly on extracted fields. A reviewer must verify the eight traffic, person-search and room cases, and the layout and text for one torn-page case. Use copies of the blank [review sheets](worksheets/) and enter the judgments specified in the rubric. Use the source language for literal text. Map an unambiguous translated work title or proper name to its canonical label before scoring a title or name. Apply the same policy to each configuration. Keep the evidence for human decisions with the run.

## Reproducing the reported pilot

Run `python3 poirot.py baselines` to verify the published arithmetic offline. It reads [task-level values](results/ratios.csv), multiplies by the indicated multiplier (1 for points, 100 for proportions), and checks the [task table](results/scores.csv) and [summary](results/means.csv). Fractions are evaluated exactly. A decimal in the archive has the precision reported by the task owner. Averages use that recorded precision before two-decimal, half-up display rounding. A fresh evaluation uses full case precision except where a component rubric prescribes rounding.

Timeouts (†) and explicit abstentions (‡) earn zero on the affected item. A task can still earn points on other items. See [exception notes](results/exceptions.csv). Unmarked zeros can result from incorrect answers. The published values are aggregate records. They permit auditing the arithmetic without access to individual model conversations.

## Interpreting the reference results

- The pilot used different agent environments and did not impose a single common time budget. The paper and room rubrics were finalized after the first runs and applied to the recorded submissions. The two unfinished paper runs are timeouts.
- The case set preserves the selected scored conditions. Cube sequence accuracy is the main metric. The two basic vibration tests and three loudspeaker tasks contribute one task mean. One invalid S06 peak list was reviewed component by component. See the [vibration rubric](tasks/vibration.md).
- Use `--lang original` for the closest comparison with the pilot. English translations are provided for new runs. Report language, model configuration, agent, tools, attempt policy and time budget alongside any new score. The pilot did not test the translated prompt set as a separate condition.
- Some prompt details varied across earlier runs. Desk typing included an earlier wording, and one older campus example contained a target coordinate. The distributed example is unrelated to the target sites. The cup uses its second measurement. The recorded bottle result for GLM uses the third valid attempt. The cards entry for GLM was labeled Extra High. One yangqin run changed modes and retains the label assigned by the task owner.
