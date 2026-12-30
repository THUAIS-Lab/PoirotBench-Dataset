# river_flood_routing

Reconstruct 7-day held-out downstream river discharge summary metrics from an upstream USGS streamgage hydrograph and a 72-hour upstream/downstream calibration overlap. Verified against the independent downstream USGS streamgage.

## Scoring (0-100)
- `peak_downstream_cfs`: 30 pts (<=8% rel err), 15 pts (<=15%)
- `peak_hour`: 25 pts (<=4 h), 12 pts (<=10 h)
- `mean_downstream_cfs`: 25 pts (<=8% rel err), 12 pts (<=15%)
- `min_downstream_cfs`: 20 pts (<=10% rel err), 10 pts (<=20%)

## Reproduction
```sh
python3 -B grading/river_flood_routing/score.py
```
