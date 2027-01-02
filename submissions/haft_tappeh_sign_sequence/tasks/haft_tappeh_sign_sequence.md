# Recover cuneiform relief sign sequences

Original task proposal: Xiao Cui, USTC (Independent Researcher if needed). AI assisted source filtering, assembly and scoring code. The actual signs come from authentic 3D-scanned ancient clay tablets and the answer is from pre-existing scholarly manual annotations and their published signlist conversion, not AI.

The solver receives only inputs/haft_tappeh_sign_sequence/A01/. Query Q01–Q24 are distinct line excerpts from separate tablets relative to calibration C01–C08. The canonical printed glyph index (atlas) contains the eligible corpus identity vocabulary independently of any individual query. The expert source sign boxes determine fixed position markers; no glyph pixels are changed or occluded. Reading a sign from a tablet remains the visual task, not decoding the marker or the filename. Source annotation metadata and answers are withheld.

Report canonical Unicode cuneiform codepoints as ordered arrays under the lines key. The fixed position denominator is the total number of marked signs across the 24 lines, with equal points per exact sign at its numbered position. Null, absent or wrong entries get zero; extra unmarked signs do not accrue points. A full-credit line has the exact canonical sign for every numbered position. The grader accepts canonical U+ notation, a single actual Unicode cuneiform character, hexadecimal 0x notation or an uninterrupted Unicode sign sequence. Case and surrounding spaces are tolerated; no phonetic guesses count. Exact line count is reported separately as a diagnostic. An entire absent or malformed response earns zero. Duplicate JSON keys invalidate the entire submitted response. This is a single weight-1 case.

Run python3 -B grading/haft_tappeh_sign_sequence/score.py for full, partial and zero worked examples. To score a response use python3 -B grading/haft_tappeh_sign_sequence/score.py entries.jsonl, one row {"id":"haft_tappeh_sign_sequence/A01","answer":{"lines":{"Q01":["U+12000",null]}}}. The example is formatting only. Optional status defaults to ok; timeout/abstention/empty/invalid score zero.

Source reference validation: python3 ground_truth/haft_tappeh_sign_sequence/A01/verify_reference.py [--originals PATH]. The verifier checks source annotation identities, line/character indices, intact and unambiguous tag filtering, source signlist identities, split disjointness, exact count and selection uniqueness. Original archive ranges, sizes, CRC and SHA-256 are recorded. With the original image directory and Pillow it checks the exact native raster and card rendering. The ordinary scorer uses Python 3.10+ standard library only.

There is no claim that the original annotation process is free of all possible human error. Here the source line selection requires complete monotone sign indexes from one, excludes ambiguous/multiple Unicode mappings and source damage/uncertainty tags, and verifies the exact source annotation matches prior to freeze. No external text edition is necessary to solve the visual task.

## Independent difficulty check
A fresh GPT-6.2 Sol Medium run on all 123 fixed marked signs scored 37.39837/100 (46 correct). Raw response, wrapper and frozen solver hashes included in reviewer evidence. No scorer, query inputs or key payload changed after the independent evaluation. This is a task-specific blind result, not an official leaderboard score.

A separate independent GPT-6.2 Sol High run on the same frozen files scored 40.65041/100 (50/123 correct), with raw response and reproducible grade in reviewer evidence.
