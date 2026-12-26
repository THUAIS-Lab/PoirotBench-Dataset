# Laser thermography: recovering a stationary fatigue-crack trace

**Family:** reconstruct. **Contributor:** Xiao Cui (@2018cx); task packaging and validation were AI-assisted.

## Blind run

Give the solver only `inputs/laser_thermal_crack_trace/A01/` (the English prompt, the neutral case index and 17 grayscale PNGs). Local image inspection, scripting and computation on these files are allowed. Do not consult the Internet, source dataset, ground truth, examples, grader, or prior solutions. Return one standalone JSON object. `A01` is one benchmark case: a joint audit of seven recordings, with three calibration examples. The solver predicts the horizontal coordinate of each requested row intersection, not when the laser encountered the crack or its absolute dimensions.

Normalize apparent contrast independently of each frame, then favor spatially coherent cues recurring across scan positions. A crack can be a step, a saddle between cool and warm columns, or a narrow thermal feature; the instantaneous highest contrast can come instead from the heating spot. The three calibration frames demonstrate the relationship between localized contrasts and annotated centers. Smooth joint tracing across queried rows is an input-only way of inferring compatible paths. Inspection and computational approaches are both allowed.

## Independent key and measurement uncertainty

The key comes from deposited manual segmentation masks, with the same crop windows as the paired observations. Reference = median across per-frame, per-row foreground-x medians. Altogether there are 57 queried rows. Two deposited mask centers may differ by up to 5 pixels, i.e. up to 2.5 pixels from their paired consensus. No exact subpixel metallographic measurement is claimed. Reference replay and source hashes are in the evidence folder.

## Scoring

Each recording contributes equally. A recording qualifies if at least 80% of its row estimates differ horizontally from the reference by at most 2 pixels, inclusive, and **all** its row estimates differ by at most 5 pixels, inclusive. The scorer applies the first boundary as `5 * near_rows >= 4 * total_rows`. The task score is `100 * qualifying_recordings / 7`; thus one missed recording leaves 85.714286 points (reported to six decimals). The prompt's all-recording pass means 100 points, while a correct subset receives credit. If the output is invalid JSON, any expected key is missing/duplicated, any additional key is present, or an array has wrong length, Boolean, nonfinite or out-of-bounds coordinates, the whole response scores zero. Valid numerical coordinates span 0 through native crop width minus 1, inclusive. No manual scoring or pixel rounding is used.

Python 3.10 or newer, standard library only. From the extracted package root:

```sh
python3 -B grading/laser_thermal_crack_trace/score.py
python3 -B grading/laser_thermal_crack_trace/score.py /path/to/response.json
```

The no-argument example run yields 100 for the annotation consensus and an alternative joint thermal trace, 85.714286 for six passing recordings, 42.857143 for the corroborated gradient control and 0 for an everywhere-displaced trace and a missing-recording response. A crop-midpoint control qualifies 1/7. These examples are for reviewers only. In three earlier blind GPT-6.2 Sol High runs using byte-identical clues and the same prompt, 6/7, 7/7 and 7/7 recordings met the supplied criterion (retrospectively 85.714286, 100 and 100 points). This is evidence about those runs, not a claim of low success on that model. No released dataset files, scores or media packs are altered.
