# Separating hidden stellar velocities from their pulsation clocks

## Blind run
Give the solver only the files listed by A01, including its original English prompt. The photometry plot is a diagnostic view of the same CSV, not a distinct measurement. The orbital timing calibration is supplied to avoid a broader, poorly conditioned blind ephemeris search. Use only local tools and these files. No paper, catalog lookup, independent spectroscopy, or internet. Return a single JSON object as specified; each value is a nonnegative separation in km/s. Any physically correct reconstruction strategy is allowed. The observed gap is invariant to component relabeling.

## Score
Each of the 24 actual independent spectroscopic exposures gets equal weight. A finite nonnegative value with absolute error <=4 km/s earns 100 for that exposure; >4 and <=8 earns 50; all other, omitted, or invalid epoch entries earn zero. Unknown epoch IDs cannot increase the score. A missing/malformed response earns zero for the case. Task score is the mean case score; A01 is the only case. This directly scores the continuous physical quantity, without a joint exactness gate. Formal spectroscopic uncertainties are appreciably smaller than the tolerances; they cover modeling from photometric timing and nominal orbit calibration, not just spectroscopy measurement precision. The independent measured key and multiple input-only checks are in the reviewer-only evidence.

The grader uses the Python 3.10+ standard library. From the task root, run `python3 -B grading/lighttime_spectroscopic_separation/score.py` for 100/50/0 worked controls. Grade a raw case response with `python3 -B grading/lighttime_spectroscopic_separation/score.py case_answer.json`. A single-line official envelope with `id`, `answer`, and optional `status` is also accepted. No other tools/dependencies are required to score. Optional reviewer reproduction of the sample photometry-only fit uses NumPy, SciPy, and separately documented source files.

Contributor: Xiao Cui, University of Science and Technology of China (USTC). If political or institutional considerations preclude the affiliation, Independent Researcher is acceptable. Original instrument teams and author credits appear in the evidence.

## Independent difficulty checks

Two fresh GPT-6.2 Sol High sessions scored 29.17 and 45.83 using the same isolated A01 inputs and unchanged grading; mean 37.50. Their frozen outputs and reproduction commands are in the reviewer-only evidence. The three input-only reference variants score 81.25, 100 and 97.92. No official leaderboard result is claimed.
