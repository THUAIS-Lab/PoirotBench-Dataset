# PoirotBench

[Project website](https://poirotbench.com/) · [Media packs](#media-packs) · [Case index](cases.csv) · [Scoring](SCORING.md) · [Citation](https://poirotbench.com/#citation) · [Contribute](CONTRIBUTING.md) · [WeChat & Slack](https://poirotbench.com/join) · [中文说明](README.zh-CN.md)

**What can a model reconstruct from traces of an event it did not witness?** A still image and roadside audio stand in for a traffic video. Torn fragments and the sound of paper ripping preserve clues to the order of events. PoirotBench measures how well models reconstruct hidden events, identify targets and estimate physical quantities from indirect evidence.

The first release documents **87 cases across 22 tasks**. Each case has a prompt, a plain-text answer, a JSON reference and a scoring rubric. More tasks will follow.

- **84 cases across 21 tasks** include public input media. The [media packs](#media-packs) also carry reference recordings and images for grading.
- **Three person-search videos** are withheld to protect the people shown. Their prompts, reference intervals, scoring rules and original results remain available. Look for `availability: withheld` in the [manifest](manifest.jsonl).
- **To browse offline**, open [REVIEW.html](REVIEW.html) in a local browser after cloning, or read the [answer book](ground_truth/ANSWERS.txt). Both contain solutions.

## Quick start

Use Python 3.10 or newer. The standard library covers downloading, verifying the data and scoring all cases except the flywheel measurement. For that case use Python 3.12 with the [tested dependencies](requirements-v01.txt).

```sh
git clone https://github.com/THUAIS-Lab/PoirotBench-Dataset.git
cd PoirotBench-Dataset
python3 poirot.py verify --text-only
python3 download.py --pack reconstruction_02.zip
python3 poirot.py prepare cube/P04 ../trial-01
```

Give the agent access only to the newly created trial folder and submit its prompt.txt. Use a fresh session for each case. Keep the reference answers, worksheet files, graded results and other cases outside the solver’s environment. The export copies files. If your agent can read parent directories, mount only the exported folder in a separate environment. Provide any local tools required by the task prompt there.

The default export is English. Use `python3 poirot.py prepare cube/P04 ../trial-02 --lang original` for the evaluation language. The collection has 60 Chinese prompts with English translations and 27 English prompts. A language change in the instructions does not change a transcription target.

## Media packs

Download all four archives with `python3 download.py` and check the complete installation with `python3 poirot.py verify`. The downloader checks each ZIP and its contents against [SHA-256 hashes](assets.json), skips verified files and stops if an existing file differs. Allow about 4.1 GB of working space for a full online installation.

| Archive | Size | Contents |
| --- | ---: | --- |
| [reconstruction_01.zip](https://github.com/THUAIS-Lab/PoirotBench-Dataset/releases/download/v1.0/reconstruction_01.zip) | 1435.9 MB | Side-view typing, with and without audio |
| [reconstruction_02.zip](https://github.com/THUAIS-Lab/PoirotBench-Dataset/releases/download/v1.0/reconstruction_02.zip) | 747.8 MB | Traffic, cards, cube, torn paper, reflection, desk typing, handwriting, keypad and lipreading |
| [identification.zip](https://github.com/THUAIS-Lab/PoirotBench-Dataset/releases/download/v1.0/identification.zip) | 122.3 MB | Driving route, eggs, typed poems, hand shadows, piano and yangqin |
| [estimation.zip](https://github.com/THUAIS-Lab/PoirotBench-Dataset/releases/download/v1.0/estimation.zip) | 302.0 MB | Vibration, wind, water capacity, campus audio and time of day |

If you download ZIP files from [GitHub Releases](https://github.com/THUAIS-Lab/PoirotBench-Dataset/releases) yourself, keep them together and run `python3 download.py --from-dir /path/to/zips`. You can add `--pack identification.zip` to install just one. Use `python3 download.py --list` to see the task IDs in each archive.

## Score and compare

```sh
python3 poirot.py score ../entries.jsonl
python3 poirot.py baselines
```

[How to structure entries and aggregate scores](SCORING.md) · [Detailed results](results/scores.csv) · [Timeouts and abstentions](results/exceptions.csv)

| Group | Tasks | Astra Max | Astra Ultra | Gemini Neon | GLM 5.4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Overall | 22 | 58.16 | 53.19 | 39.55 | 14.97 |
| Reconstruct | 10 | 59.18 | 58.38 | 37.55 | 15.50 |
| Identify | 7 | 61.90 | 45.83 | 29.17 | 3.57 |
| Estimate | 5 | 50.88 | 53.13 | 58.08 | 29.86 |

The reported scores include all 87 original cases. Each task contributes equally to the overall mean. With the 84 public inputs, the scorer reports completed task scores and leaves the full benchmark mean unset. The archived numbers support a separate check of the reported arithmetic. Three tasks require human review and one combines manual checks with automated matching.

## Task index

### Reconstruct

| Task | Cases | What is scored |
| --- | ---: | --- |
| [Traffic](tasks/traffic.md) | 4 | Time & path · 60 vehicles |
| [Dealt hands](tasks/cards.md) | 1 | Correctly assigned cards · 36 |
| [Cube turns from sound](tasks/cube.md) | 10 | Exact sequence · 10 recordings |
| [Torn page](tasks/paper.md) | 1 | Layout, seams and order |
| [Room in a bottle](tasks/reflection.md) | 1 | 20 scene checks |
| [Typing on a desk](tasks/bare.md) | 5 | Text similarity · 5 clips |
| [Side-view typing](tasks/side.md) | 6 | Character similarity · 6 videos |
| [Pixelated text](tasks/letter.md) | 9 | Character similarity · 9 inputs |
| [Hidden keypad](tasks/phone.md) | 1 | Digits in position · 11 |
| [Lipreading](tasks/lips.md) | 3 | Character similarity · 3 clips |

### Identify

| Task | Cases | What is scored |
| --- | ---: | --- |
| [Driving route](tasks/wheel.md) | 1 | Roads identified · 2 |
| [Egg matching](tasks/eggs.md) | 4 | Correct choices · 4 trials |
| [Person search](tasks/person.md) | 3 | Target localization · videos withheld |
| [Typed poems](tasks/poem.md) | 4 | Poems identified · 4 |
| [Hand shadows](tasks/shadow.md) | 8 | Poems identified · 8 clips |
| [Piano keys](tasks/piano.md) | 6 | Hint-adjusted score · 6 cuts |
| [Silent yangqin](tasks/yangqin.md) | 3 | First titles · 3 pieces |

### Estimate

| Task | Cases | What is scored |
| --- | ---: | --- |
| [Silent vibrations](tasks/vibration.md) | 5 | Five clips · equal weight |
| [Wind force](tasks/wind.md) | 4 | Exact grade · 4 clips |
| [Water capacity](tasks/pour.md) | 2 | Interval score · 2 vessels |
| [Campus audio](tasks/location.md) | 3 | Distance score · 3 clips |
| [Time of day](tasks/time.md) | 3 | Time score · 3 clips |

## File layout

| Path | Contents |
| --- | --- |
| `manifest.jsonl` | One record per case. Paths start at the dataset root. The prompt, prompt_en, answer_text, ground_truth, rubric, reference_files and sha256 fields locate the components. |
| `inputs/<task>/<case>/` | The evaluation-language prompt and its allowed evidence. |
| `prompts/en/` | English translations of Chinese prompts. For English-language cases both manifest pointers use the same file. |
| `ground_truth/<task>/<case>/` | answer.txt, answer.json and any additional reference material. The [answer book](ground_truth/ANSWERS.txt) collects all 87 written keys. |
| `tasks/` and `worksheets/` | Scoring rules, field examples, blank forms and evidence filenames. |
| `results/` | Four configurations, task scores, aggregates and exception flags. |
| `download.py` and `assets.json` | Selective media installation and archive verification. |
| `poirot.py` and `scoring.py` | Local case export, validation and evaluation. |

See [source notes](SOURCES.md) before redistributing any media. The materials include third-party recordings and content from contributors. No blanket license for those works is implied.

## Contribute a task

Still shaping an idea? [Join us on WeChat or Slack](https://poirotbench.com/join) to discuss which clues to share and how to verify an answer. No files or GitHub issue needed.

**[Submit a task by pull request](CONTRIBUTING.md#submit-a-task-by-pull-request)** or **[propose an idea](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=idea.yml)**. A complete task can go straight to a PR. Use the [task kit](contributing/README.md) for the inputs, prompts, independent answer key and scoring script. Keep large files in the downloadable archive. Prefer to skip Git? [Send the ZIP](https://github.com/THUAIS-Lab/PoirotBench-Dataset/issues/new?template=task.yml) and a maintainer can open the PR. Check [public sharing, review and credit](CONTRIBUTING.md) first.

## Media handling

Location tags and auxiliary data tracks were removed from [seven distributed inputs](release.json). The original audio and video streams were retained. Footage may include bystanders, voices or other incidental details. See [source credits and usage notes](SOURCES.md).
