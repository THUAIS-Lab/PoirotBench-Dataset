"""Deterministic, standard-library PoirotBench grader (CC BY 4.0)."""
import json
import sys
from pathlib import Path

CASE_ID = "limited_angle_cavity_corridors/A01"
HERE = Path(__file__).resolve()


def unique(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"Duplicate key: {key}")
        data[key] = value
    return data


def invalid_constant(value):
    raise ValueError(f"Not a JSON value: {value}")


def decode(text):
    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid_constant)


def points(answer, reference):
    if type(answer) is not dict or set(answer) != {"cases"} or type(answer["cases"]) is not dict:
        return 0.0
    actual, expected = answer["cases"], reference["cases"]
    if set(actual) - set(expected):
        return 0.0
    n = sum(actual.get(case) == code for case, code in expected.items())
    return round(100 * n / len(expected), 6)


def read_key():
    path = HERE.parents[2] / "ground_truth" / CASE_ID / "answer.json"
    key = decode(path.read_text(encoding="utf-8"))
    if key["id"] != CASE_ID:
        raise ValueError("Unexpected reference case")
    return key["answer"]


def score_submission(text, reference):
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != 1:
        return 0.0
    try:
        entry = decode(lines[0])
    except (ValueError, RecursionError, OverflowError):
        return 0.0
    if type(entry) is not dict or entry.get("id") != CASE_ID or entry.get("status", "ok") != "ok":
        return 0.0
    return points(entry.get("answer"), reference)


def main(argv):
    ref = read_key()
    if not argv:
        examples = decode(HERE.with_name("examples.json").read_text(encoding="utf-8"))
        for ex in examples:
            value = points(ex["answer"], ref)
            if ex["id"] != CASE_ID or value != ex["points"]:
                raise SystemExit(f"Example failed: {ex['why']}: {value}")
            print(f"{value:g}: {ex['why']}")
    elif len(argv) == 1:
        try:
            data = Path(argv[0]).read_text(encoding="utf-8")
        except UnicodeDecodeError:
            data = ""
        value = score_submission(data, ref)
        print(json.dumps({"id": CASE_ID, "points": value, "task_score": value}))
    else:
        raise SystemExit("Usage: python3 -B score.py [responses.jsonl]")


if __name__ == "__main__":
    main(sys.argv[1:])
