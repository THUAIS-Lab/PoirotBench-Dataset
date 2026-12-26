# PoirotBench task kit

Use this kit to submit one task with one or more cases. Python 3.10 or newer is sufficient. The kit runs locally and never uploads files. A submission is a candidate for review.

Only an idea? [Open an idea issue](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=idea.yml) with a short solution sketch. No files are needed.

## 1. Try the example

From the directory containing this file, run the commands below. The synthetic example demonstrates the format. It is deliberately easy and is excluded from the benchmark.

```sh
python3 -B example/grading/gates/score.py
python3 check_task.py pack example
python3 check_task.py check gates.zip
```

The task author supplies the scoring script. A single script may cover all cases. The kit checks the package structure and leaves scoring to your script.

The example tests a cart passing two optical gates. The scoring examples should return 100, 60, 40 and 0. The ZIP contains a generated candidate manifest and only the declared files. Save an earlier ZIP elsewhere before packing another version with the same name.

## 2. Build a task

```sh
python3 check_task.py new shadow_speed
```

This creates a starter folder. Replace the empty fields and add the actual data. Choose a short lowercase ID such as `shadow_speed`. Use letters, digits and underscores. Use plain filenames with letters, digits, underscores, dots or hyphens and no spaces. Use UTF-8 for text. The following paths are relative to the new folder.

| File | What to provide |
| --- | --- |
| `task.json` | Title, category, difficulty, an input-only solution, sources, reuse terms, privacy review, grading method and case list. See [example/task.json](example/task.json). |
| `inputs/shadow_speed/A01/prompt.txt` | The exact original prompt. State the target, allowed information, output fields, units and hints. |
| `inputs/shadow_speed/A01/` | The exact privacy-safe files given to the agent. Replace the example name in `inputs` with your filenames. |
| `prompts/en/shadow_speed/A01.txt` | Include an English translation when the original prompt is in another language. Keep transcription targets in the original language. |
| `ground_truth/shadow_speed/A01/answer.txt` | Human-readable answer and verification instructions. |
| `ground_truth/shadow_speed/A01/answer.json` | Set `id` to `shadow_speed/A01`. Put the answer fields in `answer` and list local evidence filenames in `evidence`. |
| `ground_truth/shadow_speed/A01/evidence.md` | Describe the independent reference. Supply the underlying measurement, annotation record or second view here. Replace or extend this file with named evidence in the same folder. |
| `tasks/shadow_speed.md` | Explain the blind run, allowed tools, dependencies, scoring command and any human review procedure, uncertainty, weights, partial credit and normalization. |
| `grading/shadow_speed/score.py` | Supply your own scoring script. List it first in `grading_files`, followed by any required files. You may rename it or use another language. Put the command for the worked examples in `scoring_command`. |
| `worksheets/shadow_speed.md` | For human or hybrid grading, add a blank worksheet with observable criteria and list it in `grading_files`. Explain how to convert a completed sheet into fields for your script. |
| `grading/shadow_speed/examples.json` | An array of responses with fields `id`, `answer`, `points` and `why`. Give a full-credit and zero-credit answer plus at least one partial example if applicable. |

The `category` field in `task.json` is optional. Use an existing family (`reconstruct`, `identify`, `estimate`), a combination such as `estimate + reconstruct`, or a new name such as `causal reasoning`. Write the name on one line. If you omit it or leave it blank, the kit records `undecided` for review.

Choose a grading method from `automatic`, `human` and `hybrid`. Use a positive integer weight per case. Each case needs its own ID, inputs, prompt, answer and evidence. Duplicate the case entry and folders for additional cases. Keep grading files outside all solver directories.

Your script should accept a new response or a completed set of human judgments, compare the relevant fields and report a case score. Document the expected format, environment and invocation in the rubric. For example, a reviewer can mark each of 20 scene checks as pass or fail. The script awards five points per passed check. A reviewer who marks 14 passes should get 70 points.

For a binary task, set `partial_credit` to false and omit intermediate scores. Otherwise explain the partial-credit levels and boundary cases. Convert each case to 0–100. The task score is the sum of weighted case scores divided by the sum of case weights. Each task has equal weight in the overall score. Give a reason for unequal case weights.

## 3. Verify the data

- Run the task from the prompt and its listed inputs alone. Make sure that filenames, overlays, metadata and secondary streams do not reveal the answer. Independently verify the key and reproduce the example scores.
- Document the sources and the permission or license covering **public redistribution and reuse** of all inputs, references, code and annotations. Keep any consent documents private. Third-party credit alone does not establish permission.
- Inspect faces, voices, screens, identifiers, location data, filenames, embedded tracks and metadata. Remove private information from the source and reference files and retest the final sanitized copy. Only then set `cleared_for_release` to true.

## 4. Package and submit

```sh
python3 check_task.py pack shadow_speed
python3 check_task.py check shadow_speed.zip
```

The packer creates a ZIP next to your folder, records a SHA-256 for the listed evaluation files and prints the archive digest. The candidate manifest uses the dataset’s field names. It is separate from the released index.

**[Submit a task by pull request](https://github.com/THUAIS-Lab/PoirotBench-Dataset/blob/main/CONTRIBUTING.md#submit-a-task-by-pull-request).** You can open a PR without an issue. In your fork of the dataset, run the following from the repository root. Adjust the ZIP path if necessary.

```sh
python3 contributing/check_task.py prepare-pr ../shadow_speed.zip
```

The command validates the archive and creates `submissions/shadow_speed/` locally. Inspect this directory before committing. It includes the task metadata, rubric, prompts, text and JSON keys, primary scoring script, examples and archive digest. Keep the full inputs, evidence and additional dependencies in the ZIP. The command does not run scoring code, modify Git or upload anything.

Attach the complete ZIP (up to 25 MB) to your PR or link a versioned public download that works while signed out. Include the SHA-256, version, provenance, reproduction instructions and scores. Check privacy and reuse rights before uploading. GitHub attachments are public.

Prefer to skip Git? [Send a ZIP](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=task.yml) and a maintainer can open the PR. If you previously proposed the idea, add the package to the same issue.

A passing check covers structure and consistency. Human reviewers still need to verify rights, privacy, the actual evidence, difficulty and scores. The checker neither executes submitted graders nor edits the benchmark. See [the review record](REVIEW_TEMPLATE.md).
