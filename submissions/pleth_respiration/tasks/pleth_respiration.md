# pleth_respiration

## Overview
Recover mean heart rate (`mean_hr_bpm`), mean respiratory rate (`mean_rr_brpm`), and half-window respiratory trend (`rr_trend`) strictly from a raw 180-second optical finger photoplethysmogram (`pleth.csv`, 125 Hz). Synchronized clinical 3-lead ECG and thoracic impedance pneumography establish independent ground truth.

## Scoring (0-100 per case, equal case weights)
- **Heart rate (30 points):** `|pred - gt| <= 1.5` BPM -> 30 pts; `<= 3.0` BPM -> 15 pts; else 0.
- **Respiratory rate (50 points):** `|pred - gt| <= 1.0` BrPM -> 50 pts; `<= 2.0` BrPM -> 25 pts; `<= 3.0` BrPM -> 10 pts; else 0.
- **Trend (20 points):** exact match on `rr_trend` (`increasing` / `stable` / `decreasing`) -> 20 pts; else 0.

## Reproduction
```sh
python3 -B grading/pleth_respiration/score.py
```
