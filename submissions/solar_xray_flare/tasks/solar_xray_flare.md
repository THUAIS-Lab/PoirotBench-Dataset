# solar_xray_flare

Reconstruct calibrated solar X-ray flare timing, log-peak flux, NOAA class letter, background baseline, and excess fluence from uncorrected GOES-18 XRS flux traces; verified independently by GOES-19.

## Scoring (0-100)
- `peak_minute`: 25 pts (<=3 min), 12 pts (<=10 min)
- `peak_flux_log10`: 25 pts (<=0.06 dex), 12 pts (<=0.12 dex)
- `flare_letter`: 15 pts exact match
- `background_flux_log10`: 15 pts (<=0.08 dex), 7 pts (<=0.16 dex)
- `excess_fluence_jm2`: 20 pts (<=12% rel err), 10 pts (<=25% rel err)

## Reproduction
```sh
python3 -B grading/solar_xray_flare/score.py
```
