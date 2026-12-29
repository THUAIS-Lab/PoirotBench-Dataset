## Contribution

<!-- For a documentation or code fix, describe the change and tests, then remove the task checklist. -->
<!-- One task per PR. An idea issue is optional. All files and attachments are public. -->
<!-- First task here? Open one PR and wait for our first reply before sending more. -->
<!-- Drafted by a coding agent? Open this as a draft and leave the contributor checks unticked until you have verified them yourself. -->

- Task ID, research question and case count
- Task family, if known. New and mixed families are welcome.
- Related issue, if any
- AI tools and models used for the task, the package or this description, and what you verified yourself

## In your own words

<!-- Write these three answers yourself, without an AI assistant. A few sentences each is enough. Chinese or English is fine. -->

- What is hidden from the solver
- Which clues point to it, and why they are enough
- What the most direct script scores, such as reading off a maximum, applying the textbook formula or averaging the inputs. If no such script makes sense, say why.

## Reproduction

- Review folder under `submissions/<task_id>/`
- Full ZIP attachment or versioned public URL, version and SHA-256
- Allowed clues, a plausible solution and how to verify it independently
- Grading command, dependencies, expected full, zero and applicable partial scores, and conversion to 0–100
- Sources, permission to redistribute and privacy checks

## Agent trial

<!-- One run on one complete case is enough. Low scores are welcome. If you can't run an agent, say so here. -->
<!-- How to set it up: https://github.com/THUAIS-Lab/PoirotBench-Dataset/blob/main/CONTRIBUTING.md#try-it-with-a-coding-agent-first -->

- Agent, model, effort setting and date
- Cases, number of runs and every score, including timeouts and missing answers
- What the agent could access, including network access, and any help it received
- Where to find the exact prompt and raw final answers
- Score of a trivial answer, if you have one

Keep answer values in the designated files. Never post private links, identifying data or consent records.

## Contributor checks

- [ ] I checked permission to redistribute all inputs, references and code, including embedded tracks and metadata.
- [ ] I tried the task with only the allowed clues and separately verified the reference.
- [ ] I reproduced the example scores and checked the review files against the ZIP.
- [ ] I wrote "In your own words" myself and have read every file in this PR.
- [ ] The published data, scores and media packs are unchanged.

## Maintainer review

- [ ] Verify the download, digest, matching review files, novelty, privacy and reuse rights.
- [ ] Try a blind case, verify the key independently and reproduce the scoring examples in isolation.
- [ ] Record a decision and next release on this PR, linking the issue if applicable.
