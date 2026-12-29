# Kitchen by ear

Work out what a cook did, and in what order, from sound alone.

## The question

Each case has 7 to 9 minutes of stereo sound recorded on glasses worn by a cook, plus one photo of the kitchen before cooking. The solver answers three things.

1. **Timeline.** Which of 17 listed jobs happened, and when?
2. **Breaks.** The cook keeps leaving one pan and coming back. When, and what was done in between?
3. **Recipe.** Which of 12 descriptions fits?

A single chop or splash is easy to name. The difficulty is in linking sounds: a scrape of the spatula says little until the solver knows which pan it belongs to.

| Case | What makes it hard | Weight |
| --- | --- | ---: |
| K01 | Two pans, with eggs, bread and butter prepared in between | 1 |
| K02 | One pan tended five times under a loud extractor fan | 1 |
| K03 | One pan at first, then one spatula moves between two sizzling pans, 11 visits in all | 1 |

The job list and the recipe list are the same in every case, so they do not hint at the answer.

## Blind run

Give the solver only the three files in `inputs/kitchen_by_ear/<case>/`. Use a new session for each case and turn off internet access. The source videos and annotations are public, so a solver that goes online could find them. Local tools are allowed, including Python and ffmpeg.

## Answer format

```json
{"id":"kitchen_by_ear/K01","answer":{"timeline":[["tap",20.0,26.0]],"breaks":[[94.0,212.0,["beat"]]],"recipe":"A"}}
```

Times are seconds from the start of the recording. Use the first complete JSON answer the solver gives.

## Scoring

The script does all the scoring. Each case is worth 100 points and the task score is the mean of the three cases.

| Part | Points | Rule |
| --- | ---: | --- |
| Timeline | 55 | F1 over stretches |
| Breaks | 30 | F1 over breaks from the first pan |
| Recipe | 15 | Correct letter |

**Times.** An error of up to 4 s earns full credit. Up to 8 s earns half. More earns none.

**Timeline.** A predicted stretch can match one reference stretch of the same job. The start must be within 8 s. Credit is the mean of the start and end credits. F1 is twice the total credit divided by the number of predicted plus reference stretches. Before matching, stretches of the same job less than 9 s apart are joined, as the prompt asks.

**Breaks.** Credit for a break is its time credit, worked out in the same way, times the agreement between the two job lists. Agreement is F1 on the longest common subsequence, so order counts. Two empty lists agree fully.

**Optional stretches.** Some actions show on video but have no clear sound label. The key lists them as `optional`. Reporting one costs nothing, in the timeline or in the breaks:

- On its own, it is ignored.
- Joined to a required stretch of the same job less than 9 s away, the joined times are accepted as well as the plain ones.
- In the job list of a break, it may be included or left out.

**Edge cases.** Malformed rows and unknown jobs count as wrong predictions. Missing parts earn zero. A timeout, refusal or unreadable answer earns zero for the case.

**Swapped pans.** A solver may separate the two pans in K03 but take each for the other. That is a wrong answer and loses most of the timeline and break points. The prompt defines the first pan as the one that had food in it first, and the recording settles which that is: only one pan is in use for the first three minutes, then the igniter clicks for the second.

## Run the scorer

Python 3.10 or newer, standard library only. From the task folder:

```sh
python3 -B grading/kitchen_by_ear/score.py
python3 -B grading/kitchen_by_ear/score.py entries.jsonl
```

The first command checks the worked examples. The second scores new answers and prints the parts for each case.

## Uncertainty

Start and end times come from human annotators and are usually good to about a second. The 4 s band covers that. Each `evidence.md` describes how the key was made and any place where the two sets of annotations disagree.

## Trial runs

Each cell lists separate attempts, scored out of 100. None timed out or failed to answer.

| Solver | K01 | K02 | K03 | Mean |
| --- | --- | --- | --- | ---: |
| Claude Opus 5.6 | 82, 52 | 76, 72 | 75, 77, 85, 84 | 74 |
| Claude Opus 5.6, prompt only | 20, 0 | 4, 6 | 2, 5 | 6 |

**Setup.** Claude Code 2.1.358 (`claude -p`), model `claude-opus-5-6`, 28 December 2026. No effort level was set, so the default applied. Each run had a new session and a container with Python, ffmpeg and no internet. It saw only the files of its case and got no help. The prompt-only runs had no recording, no photo and no tools.

**Raw answers.** The prompt as sent and every raw final answer are in `ground_truth/kitchen_by_ear/<case>/`, listed in `trials.md`.

**These runs used the version 2 files.** Version 3 has the same sound without the hidden lead-in, and the prompt no longer says "raw" in the `tip_in` job. The solvers were not run again. The version 2 answers were scored with the version 3 script, which moved four K03 scores up by 0.2 to 1.2 points and changed no other.

**Earlier versions.** In version 1, the K03 recording gave little evidence of which pan came first, and four of six attempts took each pan for the other. Scores ranged from 9 to 89. Version 2 replaced it, and no attempt since has swapped the pans. A first round on the new K03 scored 74, 66, 72 and 65 with the version 2 script. All four chose recipe D, which did not say that the mushrooms go into the same pan. The source video shows that they do, so D now says it.

No K03 attempt found either `tip_in`. Both are quiet.

## Source and changes

Perrett et al., *HD-EPIC: A Highly-Detailed Egocentric Video Dataset*, CVPR 2025. [Project](https://hd-epic.github.io/) · [Data](https://doi.org/10.5523/bris.3cqb5b81wk2dc2379fx1mrxh47) · [Annotations](https://github.com/hd-epic/hd-epic-annotations)

Licence: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The inputs and keys are for non-commercial use.

Changes made: the sound was cut to a shorter clip at packet boundaries, without re-encoding, and the video and metadata were removed. One frame was saved as a photo. Household items at the edge of two photos were blacked out. The action, sound and recipe annotations were filtered, joined and relabelled to form the key.
