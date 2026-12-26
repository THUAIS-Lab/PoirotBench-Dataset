# Recovering polarized radio emission across an omitted interferometer baseline

## Blind run

Supply only the original English prompt and its three listed assets. The coverage plot is a diagnostic view of the supplied tables, not an additional independent observation. Using local code and physics, infer enough of the compact polarized brightness distribution to predict actual complex Q/U visibilities at an independent high-resolution baseline. The withheld station pair's Stokes I measurements supply physical morphology clues, but no Q or U values. Do not look up the source identity or external data. Multiple independently observed sessions capture variation over time. Any physically justified image-space or Fourier-space inversion is acceptable.

## Score

The measured complex Stokes Q and U at each of 32 independent observation windows are scored separately. Compare the Euclidean modulus of the complex error in mJy with the row's full-credit radius; 100 for inclusive radius, 50 up to twice the radius, 0 beyond. The positive per-row radius accounts for formal uncertainty and a calibration/model-discrepancy floor. Each of the 64 complex quantities has equal weight, and A01 is the single equally weighted case. Missing or malformed complex pairs score zero. Extra keys cannot increase credit; duplicate JSON keys and malformed envelopes invalidate the response. There is no exact-all gate.

The standard-library scorer checks examples and grades case responses:

    python3 -B grading/polarimetric_baseline_inversion/score.py
    python3 -B grading/polarimetric_baseline_inversion/score.py response.json

The first command tests full, partial, missing, malformed, zero and inclusive boundary examples. The second accepts the raw answer object or an official envelope with id, answer and optional status. The scoring script does not depend on the optional NumPy/SciPy/pandas/Matplotlib reviewer replay and reference tools.

Contributor: Xiao Cui, University of Science and Technology of China (USTC). Independent Researcher is acceptable if institutional considerations preclude the affiliation. Source credit appears in reviewer-only evidence.
