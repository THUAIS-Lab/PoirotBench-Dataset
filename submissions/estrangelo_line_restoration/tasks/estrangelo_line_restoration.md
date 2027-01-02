# Estrangelo line restoration

Original task proposal: Xiao Cui / USTC (Independent Researcher if necessary). AI assisted the assembly, scoring implementation and checking; the underlying source readings are pre-existing human-corrected annotations of a different medieval manuscript, not AI outputs.

Give the agent only inputs/estrangelo_line_restoration/A01/. No original source, answer, metadata or further text edition; standard offline image tools are permitted. Sixteen independent calibration lines and their normalized transcripts are allowed, and 32 query strips are scored. This is a diplomatic reading exercise, not a line matching task. Original line breaks are preserved. Every scored word refers to a lexical item in the source annotation.

Run Python 3.10+ standard-library scorer: python3 -B grading/estrangelo_line_restoration/score.py [entries.jsonl]. Without arguments it checks the supplied worked examples. With a JSONL response file use a single row {"id":"estrangelo_line_restoration/A01","answer":{"lines":{"Q01":"ܠܐ ܐܠܐ"}}}. This uses a format illustration only. The optional status may be ok, timeout, abstention, empty or invalid; all but ok score zero.

Normalize NFC then keep U+0710–U+072F Syriac base letters, retaining spaces or punctuation as boundaries and ignoring combining marks. Non-Syriac alphabetic text is not accepted as a Syriac line reading. For each exact keyed line compute word Levenshtein distance, including deletions, insertions and substitutions at equal cost. Sum error counts over query lines and divide by the sum of source word counts. Case score = 100 * max(0, 1 - summed errors / total source words), with a single weight-1 case. Exact line count is diagnostic and does not change word accuracy. Missing responses mean deletions; extra dictionary fields outside the queried IDs are ignored; exact duplicate JSON keys invalidate the response. This partial credit is the standard word recognition measure, not a post-hoc hardness threshold.

Source replay: python3 ground_truth/estrangelo_line_restoration/A01/verify_reference.py --originals /path/to/originals verifies independent PAGE/ALTO transcription agreement and grayscale crop masking. Without originals verifies source annotations, packaged hashes and unique query/calibration line text. It uses Pillow only for optional pixel-level replay. Full provenance and license in ground truth files.

## Independent difficulty check
One fresh GPT-6.2 Sol Medium trial on all 32 complete query images scored 20.37/100 (86 errors / 108 reference words). The exact frozen response, score reproduction JSONL wrapper, and input hashes are in reviewer-only evidence. This is a task-specific blind difficulty check, not a published leaderboard result.
