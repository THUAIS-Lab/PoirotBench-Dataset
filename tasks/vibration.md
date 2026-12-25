# Silent vibrations

Estimate physical vibration and acoustic events from silent motion.

[Dataset](../README.md) · [Scoring guide](../SCORING.md) · Structured scoring

## Scoring

All five cases have equal weight. The two pass/fail cases and three loudspeaker cases each produce a score out of 100. Use the solver's stated analysis window and first complete answer.

### V01 · Flywheel

Enter `start_s`, `end_s` and the solver’s single preferred `hz`. Fix the window from the solver's evidence before looking at the reference. The speed changes. Comparing every estimate to one constant frequency would change the test. The evaluator reads the same interval in the withheld two-channel recording, downsamples by 12 using a polyphase filter and averages Hann periodograms across channels (524,288 FFT points). Sample endpoints are truncated after conversion to the new sampling rate. Let f be the strongest peak from 20 through 120 Hz. Award 100 if `|hz − f| ≤ 0.01 f`, otherwise 0. The reference lists measured example windows. This one case uses the additional libraries in [requirements-v01.txt](../requirements-v01.txt).

### V02 · Bass

Enter `events` as an ordered list of `[onset in seconds, frequency in Hz]`. Match each reference onset to the nearest unused predicted onset within 0.30 s. A match counts if `|1200 log₂(predicted Hz / reference Hz)| ≤ 50`. Award 100 only if all six primary events pass. The last five events are diagnostics. The [measurement sheet](../ground_truth/vibration/V02/reference.csv) gives notes and measurement intervals.

### S06–S08 · Loudspeakers

Score only the first 10 seconds. The field `hz` contains exactly 20 estimates in 10–55 Hz, or null for missing values. The reference mask `use` selects reliable windows. Peaks are ascending in seconds from 0 to 10, separated by at least 0.30 s. Enter a period in 0.50–4.50 s or null, and a single title without artist or null.

| Component | Points | Computation |
| --- | ---: | --- |
| Frequency | 35 | Mean credit over included windows. Error ≤1, ≤2, ≤4 or >4 Hz earns 1, 0.7, 0.3 or 0. A missing estimate earns 0. |
| Changes | 20 | F1 for jumps ≥3 Hz, matching both boundary and direction. Both adjacent windows must be included. A missing value yields no proposed jump there. |
| Peaks | 25 | Average of two one-to-one time-matching F1 scores at ±0.10 and ±0.20 s. |
| Period | 10 | Minimum relative error to an accepted period. Error ≤2%, ≤5%, ≤10% or larger earns 10, 6, 3 or 0 points. |
| Title | 10 | Exact title after case, punctuation and whitespace normalization. |

F1 is twice the matched count divided by the total number of proposed and reference events, with zero for an empty denominator. Sum the components and round the recording to three decimals. In the pilot, the reviewer discarded the invalid peak list in one GLM S06 submission and retained the other components. The new scorer flags invalid spacing for review.

For V02 a minimal field example is `{"events":[[1.1,41.3]]}`. For a loudspeaker case the shape is `{"hz":[…20 values…],"peaks":[0.4,1.7],"period":null,"song":null}`.

## Input to the grader

This example illustrates the fields to enter after extracting or reviewing an answer.

```json
{"id":"vibration/V01","answer":{"start_s":2.0,"end_s":3.0,"hz":60.0}}
```

## Evaluation cases

Run `python3 download.py --pack estimation.zip` from the dataset root to install this task’s media. Give the solver only the files exported by `poirot.py prepare`.

| Case | Condition | Weight | Input | Prompt | Reference | Evidence |
| --- | --- | ---: | --- | --- | --- | --- |
| V01 | flywheel | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/vibration/V01.txt) · [中文](../inputs/vibration/V01/prompt.txt) | [Text](../ground_truth/vibration/V01/answer.txt) · [JSON](../ground_truth/vibration/V01/answer.json) | `wheel.wav` |
| V02 | bass | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/vibration/V02.txt) · [中文](../inputs/vibration/V02/prompt.txt) | [Text](../ground_truth/vibration/V02/answer.txt) · [JSON](../ground_truth/vibration/V02/answer.json) | `audio.wav` · [reference](../ground_truth/vibration/V02/reference.csv) |
| S06 | speaker | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/vibration/S06.txt) · [中文](../inputs/vibration/S06/prompt.txt) | [Text](../ground_truth/vibration/S06/answer.txt) · [JSON](../ground_truth/vibration/S06/answer.json) | [truth](../ground_truth/vibration/S06/truth.json) |
| S07 | speaker | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/vibration/S07.txt) · [中文](../inputs/vibration/S07/prompt.txt) | [Text](../ground_truth/vibration/S07/answer.txt) · [JSON](../ground_truth/vibration/S07/answer.json) | [truth](../ground_truth/vibration/S07/truth.json) |
| S08 | speaker | 1 | [Media](../README.md#media-packs) | [EN](../prompts/en/vibration/S08.txt) · [中文](../inputs/vibration/S08/prompt.txt) | [Text](../ground_truth/vibration/S08/answer.txt) · [JSON](../ground_truth/vibration/S08/answer.json) | [truth](../ground_truth/vibration/S08/truth.json) |
