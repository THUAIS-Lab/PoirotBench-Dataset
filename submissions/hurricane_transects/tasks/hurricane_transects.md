# Wind across the eye from a single ground radar

A solver receives a single case directory with the Chinese prompt, track.csv and radar.npz. When needed use the corresponding English prompt under prompts/en. Permit local numerical tools and plots. Prohibit external data, network access, model calls, other cases, pretrained weights and source lookup. Directories outside the supplied case and any previous outputs must be inaccessible. Request a short method note and runnable analysis for review. Grade only the first and only final JSON. Keep this rubric, all observations and trial evidence private during evaluation.

## Measurement and verification

Use the A line of the vortex message for the common time zero. Match the U line flight identifier to the HDOB headers. Recover the observation time from the first field. See the [HDOB specification](https://www.nhc.noaa.gov/pdf/HDOB-specification.pdf) for the flight-level direction and speed and the final two-digit quality flag. Keep observations in the inclusive 24-minute window with the fields present and flags 00, 01, 03 or 05. These are the codes present here with usable navigation and flight-level winds. The three omitted R01 observations have flag 04. Check for repeated times before sorting.

Use the WGS84 inverse geodesic from the radar to the reported position. Let α be the initial bearing and β the forward bearing at the aircraft. Position is the geodesic distance times (sin α, cos α). The meteorological wind direction θ is a bearing *from*. Add the convergence α−β to θ before converting. With V in knots, the reference vector in m/s is −V(1852/3600) times (sin(θ+α−β), cos(θ+α−β)). Use radians in trigonometric functions and round components to four decimals. Each evidence.csv gives original file, line, wind code, rotation and resulting coordinates. The unmodified messages and retrieval hashes establish the reference. Radar sectors retain real beam sampling, unavailable gates, resolution and velocity folding. Input track positions, altitude and times omit the wind.

The airborne measurements average 30 seconds in a moving parcel of air. Radar velocities are from moving scatterers over a finite beam. Interpolation and folding uncertainty are part of this reconstruction problem. Different fields can fit one radar projection. The reference is one measured vector sequence and exact agreement is not expected.

## Scoring

A response must be exactly an object with one uv list of finite numeric pairs, in track order. A boolean is not a number. The allowed keys and row count are strict. Invalid or absent answers earn zero. With predicted vectors pᵢ and observed vectors yᵢ in the common plane, use 100 max(0, 1 − ∑‖pᵢ − yᵢ‖₂ / ∑‖yᵢ‖₂). Each case has weight one and the task score is their arithmetic mean. The all-calm predictor earns zero. A half-strength reference earns 50 and an exact reference 100.

Use Python 3.10+ and its standard library in the unpacked archive.

```sh
python3 grading/hurricane_transects/score.py --examples
python3 grading/hurricane_transects/score.py --case R01 response.json
python3 grading/hurricane_transects/score.py submissions.jsonl
```

Each JSONL row must contain id and answer, or id and status. A status is one of empty, abstention, timeout and invalid. An explicit non-answer status scores zero. Missing JSONL rows suppress the task mean until all cases are accounted for. Duplicate or unknown IDs invalidate the batch file. The grader reads data only.

## Pilot observations and controls

|Case|Storm|Samples|Track only|Folded|Constrained|Combined|Exploratory|Exploratory refined|Independent|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|R01|Ian|46|64.39105|0.87214|77.94839|80.72403|41.08414|42.84736|85.84145|
|R02|Idalia|48|67.24457|0.00000|85.19820|87.02845|85.17895|86.96645|85.76446|
|R03|Milton|49|70.98038|0.00000|63.66474|66.00215|64.15585|67.82929|78.78117|
|R04|Beryl|48|35.53186|12.97702|74.29795|79.79718|0.00000|0.00000|83.51777|
|R05|Helene|48|64.67634|0.00000|69.43182|77.69608|68.44960|75.80496|80.34064|

A prescribed circular wind profile centered at the fix gives a substantial track-only score. A second baseline projects nearest uncorrected folded Doppler data onto the grid axes. The stronger method fits a translating, rotating wind field to wrapped velocities, then updates local radial residuals with a weighted median. A less constrained search sometimes converges to a poor solution. All control values are preserved. Compare paired cases and avoid extrapolating a population success rate from these few historical flights. See each review.md for agent configuration, score and input checks.

## Credit and reuse

NOAA NEXRAD Level II observations are available under the [NOAA open data terms](https://registry.opendata.aws/noaa-nexrad/). The NHC archive distributes historical U.S. Air Force reconnaissance messages. The underlying U.S. government material is in the public domain in the United States and is not subject to U.S. copyright protection. See the [NWS notice](https://www.weather.gov/disclaimer). There is no claim of ownership of the observations. The selection, coordinate conversions, masks and all task materials are independent research work. No government affiliation or endorsement is implied. These transformed data and estimates are for historical evaluation only.

## Reproduce the most direct script

`grading/hurricane_transects/direct_baseline.py` reads only track.csv and evaluates the same fixed circular prior recorded above. Its parameters are fixed across all five cases, without aircraft wind observations or radar fitting. The script reproduces the stored track-only predictions exactly. An all-zero wind answer is the trivial control and earns zero.

```sh
python3 grading/hurricane_transects/direct_baseline.py inputs/hurricane_transects/R01 > direct.json
python3 grading/hurricane_transects/score.py --case R01 direct.json
```
