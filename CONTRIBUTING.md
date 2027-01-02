# Contribute to PoirotBench

What can an agent infer from the clues alone? How would you check the answer independently? We welcome hard, solvable tasks from any field.

| What you have | Where to start |
| --- | --- |
| A complete task | **[Submit a task by pull request](#submit-a-task-by-pull-request)**. You can go straight to a PR. |
| An early idea | [Discuss it on WeChat or Slack](https://poirotbench.com/join). No files or GitHub issue needed. |
| A research question | **[Propose an idea](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=idea.yml)**. Describe the clue, the target, a plausible solution and the independent check. No files or model runs needed. |
| A package, but no Git workflow | **[Send a ZIP](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=task.yml)**. A maintainer can open the PR for you. If you have an idea issue, add the package there. |

**Task families are open.** The first release groups tasks into reconstruction, identification and estimation. You can combine families, propose a new one or leave the choice to reviewers. Tell us what your task tests and how to verify the answer.

**Both issues and pull requests are public.** Share only material cleared for public distribution. Do not post personal details, credentials, raw private footage or signed consent forms. If authorization is uncertain, describe the idea without sharing files.

## What makes a task reusable?

1. **A blind run.** Include at least one complete case, the exact sanitized inputs, the original prompt and an English version. State allowed information, tools, output format, units and any hints. A reviewer should be able to try the task without seeing answers, source filenames or other cases.
2. **An independent key.** Supply plain-text and JSON answers, supporting evidence and instructions for checking it. A synchronized second view, instrument log or recorded action sequence can establish the answer. Explain measurement uncertainty and alternative valid answers. A model prediction alone cannot establish ground truth.
3. **A score someone else can reproduce.** As the task author, supply the scoring script, dependencies and a command to reproduce the example scores. One script can cover all cases in a task. When human judgment is needed, provide a worksheet with observable criteria and have the script aggregate the recorded decisions. Define tolerances, partial credit, handling of missing responses, case weights and a conversion to 0–100. Include worked examples. Use the [scoring guide](SCORING.md) for aggregation.
4. **Permission and privacy.** Describe who produced every input and reference, the license or permission covering public reuse and redistribution, and any transformations. Check faces, voices, screens, names, locations, metadata and extra tracks. Remove identifiers and recheck that the sanitized clues still work. Keep evidence of permission privately.

## Try it with a coding agent first

Before submitting a complete task, run at least one complete case with any agent you have, such as Claude Code, Codex, GLM or Kimi. One run is enough. Low scores are welcome, since a model failure can be useful evidence of difficulty. You do not need a run on each of our four configurations. If you can't run an agent, tell us and we can help.

- **Start clean.** Use a new session and a new folder for every case and every model. Include only the prompt and its input files, with neutral filenames. Keep answers, grading files, other cases and earlier outputs where the agent can't read them.
- **Set the limits.** Local code and tools are fine unless the task prompt says otherwise. Web search, looking up the source and calling other models are not. Turn off network access for the agent's tools if you can. Otherwise, state the rule in the prompt and check the log afterwards.
- **Don't help.** Give no hints or feedback during the run, and score one final answer. If you had to ask the agent to wrap up, say so.
- **Report what happened.** List the agent, model, effort setting, date, number of runs and every score, including timeouts and missing answers. Keep the exact prompt and raw final answers with the evidence in the case's `ground_truth` folder. If a run saw anything it shouldn't have, label it and don't count it as a blind result.

Report two more numbers:

- **The most direct script (required).** Write the shortest program you can that uses only the inputs, such as reading off a maximum, applying the textbook formula or averaging the inputs, and score it. This shows how much of the task is left once the obvious computation is done. If no such script makes sense for your task, say why.
- **A trivial answer (if possible).** Score a constant guess or a run with the prompt only. This shows how much of the score comes from the clues.

## Submit a task by pull request

Use one PR per task. Include all its cases together. If you have an idea issue, link it in the PR. No prior issue is required.

- **Start with one.** If this is your first task here, open a single PR and wait for our first reply before sending more. We are a small team, and an early answer on fit saves you from rebuilding several tasks.
- **Agent-drafted PRs start as drafts.** If a coding agent wrote the PR, open it as a draft, name the agent and model, and leave the contributor checks unticked. Mark it ready once you have read every file and verified the checks yourself.
- **Three answers are yours to write.** The template asks what is hidden from the solver, which clues point to it and what the most direct script scores. Write these yourself, without an AI assistant, in Chinese or English. They tell us how you see the task, which a generated summary does not.

1. [Fork the dataset](https://github.com/THUAIS-Lab/PoirotBench-Dataset/fork), clone your fork and create a branch. Prepare the **full task folder** with the [task kit](contributing/README.md) outside the clone. The example below assumes the folder is named `shadow_speed` and sits next to the clone.
2. From the root of your clone, run the commands below. If you already have a ZIP from the kit, skip the pack command and point `prepare-pr` to that ZIP.

```sh
git switch -c task/shadow-speed
python3 contributing/check_task.py pack ../shadow_speed
python3 contributing/check_task.py prepare-pr ../shadow_speed.zip
```

3. Inspect `submissions/shadow_speed/`. The command copies the task description, prompts, text and JSON keys, main scoring script, worked examples and archive digest for review. Inputs, evidence and any additional dependencies stay in the complete ZIP. Check every file for private information and permission to publish. Keep the released manifest, scores and archives untouched.

```sh
git add -- submissions/shadow_speed/
git diff --cached
git commit -m "Propose the shadow_speed task"
git push -u origin task/shadow-speed
```

4. [Compare across forks](https://github.com/THUAIS-Lab/PoirotBench-Dataset/compare). Choose your fork and branch as the head and `THUAIS-Lab/PoirotBench-Dataset` → `main` as the base. Open a pull request and fill in the [template](.github/pull_request_template.md). Include the complete ZIP, its version and SHA-256, reproduction steps and expected scores. A reviewer must be able to obtain everything in the package.

### Sharing the package and revising it

Attach a ZIP of up to [25 MB](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files) to the PR or [ZIP issue](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=task.yml). For larger packages, link a versioned public download that works while signed out. Keep answers in the designated files, separate from the solver inputs. All public submission files, including answer keys, are visible to others.

For changes, update the same PR or issue with the new version, digest and a short summary. The helper never overwrites an existing review folder. For a revised PR, generate the new review files in a fresh working directory, compare them with the previous set, and commit the changes to the same branch.

## How we review

- **Scope and rights.** Decide whether this is a new task or an extension. Check the sources, reuse terms and privacy of both the solver and reference material. Request changes if the evidence is insufficient.
- **Reproduction.** Use our trusted [checker](contributing/check_task.py) on the archive. Try a case with only the allowed clues. Check the reference separately and look for leaks in metadata, filenames or alternate tracks. Reproduce full, zero and applicable partial credit. When judgment is needed, compare independent readings of the same worksheet.
- **Decision.** Record the version, digest, evidence reviewed, scores and outstanding questions on the submission PR or issue. Check that the review files match the archive. For ZIP submissions, a maintainer can prepare the PR. Accepted tasks enter the next release through a separate integration step.

Contributors with **two or more distinct accepted tasks** are eligible for authorship on the corresponding PoirotBench release. Multiple cases of one task count as one task.

## Maintainer checklist for integration

Keep the v1.0 tag and its results intact. The v1.0 runner explicitly checks for 87 cases and 22 tasks. Keep candidate files in `submissions/<task_id>/` until integration.

1. Check the declared checksum and ID against the current release. Use the trusted copy of the checker from this repository.
2. Inspect every directory. Review contributed code before running it in a clean, isolated environment. Never expose private files or credentials to a submitted program.
3. In the integration PR, map the candidate manifest to the next version’s package names and media checksums. Review the rubric, prompts, answer keys, provenance, grader registration and tests. Rebuild the case index and checksums for that version.
4. Verify a fresh install, a blind export and the scored examples. Recheck aggregation, applicability of baselines and comparability with prior releases. Keep unmeasured cases out of published comparisons until evaluated.

```sh
python3 contributing/check_task.py check /path/to/task.zip --sha256 EXPECTED_DIGEST --against manifest.jsonl --report review.md
```

The command creates a Markdown review sheet with one row per case. You can copy it into the PR or issue after reviewing it. The checker does not open a network connection or publish comments.

[Review record](contributing/REVIEW_TEMPLATE.md) · [Submission kit](contributing/README.md)
