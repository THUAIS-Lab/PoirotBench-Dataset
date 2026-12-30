# buoy_wave_seastate

Reconstruct sea-state metrics from non-uniform NOAA NDBC wave energy spectra (`wave_spectra.csv`). Verified against official NDBC stdmet logs (`reference_stdmet.csv`).

## Scoring (0-100)
- `peak_wvht_m`: 25 pts (<=0.10 m), 12 pts (<=0.20 m)
- `peak_hour`: 20 pts (<=1 h), 10 pts (<=3 h)
- `peak_dpd_s`: 20 pts (<=0.8 s), 10 pts (<=1.6 s)
- `mean_apd_s`: 20 pts (<=0.35 s), 10 pts (<=0.70 s)
- `storm_growth_ratio`: 15 pts (<=0.08), 7 pts (<=0.16)

## Reproduction
```sh
python3 -B grading/buoy_wave_seastate/score.py
```
