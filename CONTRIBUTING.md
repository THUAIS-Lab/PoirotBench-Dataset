# Contribute to PoirotBench

We welcome difficult tasks that a person can solve from indirect evidence and another person can verify independently. [Contribute a task](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new/choose) to start a discussion or submit a complete package.

| What you have | Where to start |
| --- | --- |
| A research question | Choose **Propose an idea**. Explain the clue, why the task is hard, a plausible solution and the independent check. No recordings or model runs are required. |
| A reusable task | [Prepare the package](contributing/README.md) and choose **Submit a complete task**. No prior proposal or Git experience is required. |
| An implementation | Link your submission in a pull request. Keep large files in the versioned package. Include the small text files, scoring script, any review sheet, examples and tests for review. |

**Task families are open.** The first release groups tasks into reconstruction, identification and estimation. You can combine families, propose a new one or leave the choice to reviewers. Tell us what your task tests and how to verify the answer.

**Both issues and pull requests are public.** Share only material cleared for public distribution. Do not post personal details, credentials, raw private footage or signed consent forms. If authorization is uncertain, describe the idea without sharing files.

## What makes a task reusable?

1. **A blind run.** Include at least one complete case, the exact sanitized inputs, the original prompt and an English version. State allowed information, tools, output format, units and any hints. A reviewer should be able to try the task without seeing answers, source filenames or other cases.
2. **An independent key.** Supply plain-text and JSON answers, supporting evidence and instructions for checking it. A synchronized second view, instrument log or recorded action sequence can establish the answer. Explain measurement uncertainty and alternative valid answers. A model prediction alone cannot establish ground truth.
3. **A score someone else can reproduce.** As the task author, supply the scoring script, dependencies and a command to reproduce the example scores. One script can cover all cases in a task. When human judgment is needed, provide a worksheet with observable criteria and have the script aggregate the recorded decisions. Define tolerances, partial credit, handling of missing responses, case weights and a conversion to 0–100. Include worked examples. Use the [scoring guide](SCORING.md) for aggregation.
4. **Permission and privacy.** Describe who produced every input and reference, the license or permission covering public reuse and redistribution, and any transformations. Check faces, voices, screens, names, locations, metadata and extra tracks. Remove identifiers and recheck that the sanitized clues still work. Keep evidence of permission privately.

A model failure can be useful evidence of difficulty. A submission does not need a run on each of our four configurations.

## Submit and revise

Use one issue per task. If you proposed the idea earlier, add a comment to that issue. Attach a versioned ZIP (up to [25 MB](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files)) or link a version a reviewer can download without signing in. Include its SHA-256, case count, reproduction steps and expected checks. Put the answer values in the package, outside the solver folder. The answer files in a public package are themselves public.

For revisions, keep the same issue, publish a new archive version and give the new digest with a short change summary. A fixed version lets the reviewer repeat the check on exactly the files under discussion.

## How we review

- **Scope and rights.** Decide whether this is a new task or an extension. Check the sources, reuse terms and privacy of both the solver and reference material. Request changes if the evidence is insufficient.
- **Reproduction.** Use our trusted [checker](contributing/check_task.py) on the archive. Try a case with only the allowed clues. Check the reference separately and look for leaks in metadata, filenames or alternate tracks. Reproduce full, zero and applicable partial credit. When judgment is needed, compare independent readings of the same worksheet.
- **Decision.** Record the version, digest, evidence reviewed, score checks and outstanding questions in the issue. An accepted candidate proceeds to a pull request for the next release. An issue alone does not change the benchmark. The maintainers can prepare the pull request for contributors who submit a package.

Contributors with **two or more distinct accepted tasks** are eligible for authorship on the corresponding PoirotBench release. Multiple cases of one task count as one task.

## Maintainer checklist for integration

Keep the v1.0 tag and its results intact. The v1.0 runner explicitly checks for 87 cases and 22 tasks. Review candidate files outside the published data tree.

1. Check the declared checksum and ID against the current release. Use the trusted copy of the checker from this repository.
2. Inspect every directory. Review contributed code before running it in a clean, isolated environment. Never expose private files or credentials to a submitted program.
3. In the integration PR, map the candidate manifest to the next version’s package names and media checksums. Review the rubric, prompts, answer keys, provenance, grader registration and tests. Rebuild the case index and checksums for that version.
4. Verify a fresh install, a blind export and the scored examples. Recheck aggregation, applicability of baselines and comparability with prior releases. Keep unmeasured cases out of published comparisons until evaluated.

```sh
python3 contributing/check_task.py check /path/to/task.zip --sha256 EXPECTED_DIGEST --against manifest.jsonl --report review.md
```

The command creates a Markdown review sheet with one row per case. You can copy it into the issue after reviewing it. The checker does not open a network connection or publish comments.

[Review record](contributing/REVIEW_TEMPLATE.md) · [Submission kit](contributing/README.md)
