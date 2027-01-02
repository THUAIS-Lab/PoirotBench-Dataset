"""Score a single laser_thermal_crack_trace response (Python 3.10+, stdlib)."""
import argparse
import json
import math
from pathlib import Path
import struct

TASK = "laser_thermal_crack_trace"
ROOT = Path(__file__).resolve().parents[2]
BLIND = ROOT / "inputs" / TASK / "A01"
KEY = ROOT / "ground_truth" / TASK / "A01" / "answer.json"


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def bad_constant(value):
    raise ValueError(f"nonfinite JSON value: {value}")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys,
                      parse_constant=bad_constant)


def png_width(path):
    with path.open("rb") as file:
        header = file.read(24)
    if header[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR":
        raise RuntimeError(f"invalid task fixture: {path.name}")
    return struct.unpack(">I", header[16:20])[0]


def score(response):
    ref = read_json(KEY)["answer"]
    window = {item["id"]: png_width(BLIND / item["frames"][0])
              for item in read_json(BLIND / "cases.json") if item["id"] in ref}
    result = {"case_id": f"{TASK}/A01", "points": 0.0, "recordings_passed": 0,
              "recordings_total": len(ref), "full_pass": False}
    try:
        if not isinstance(response, dict) or response.keys() != ref.keys():
            raise ValueError("response keys must be exactly Q01 through Q07")
        details = {}
        for name, target in ref.items():
            values = response[name]
            if not isinstance(values, list) or len(values) != len(target):
                raise ValueError(f"{name}: incorrect array length")
            if any(type(x) not in (int, float) or not 0 <= x <= window[name] - 1
                   or not math.isfinite(x) for x in values):
                raise ValueError(f"{name}: non-numeric, nonfinite, or out-of-bounds coordinate")
            errors = [abs(x - x_ref) for x, x_ref in zip(values, target)]
            near = sum(e <= 2 for e in errors)
            success = 5 * near >= 4 * len(target) and max(errors) <= 5
            details[name] = {"within_2px": near, "rows": len(target),
                             "max_error_px": max(errors), "pass": success}
        count = sum(d["pass"] for d in details.values())
        result.update(points=100 * count / len(ref), recordings_passed=count,
                      full_pass=count == len(ref), details=details)
    except (ValueError, TypeError, OverflowError) as error:
        result["error"] = str(error)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("response", nargs="?", type=Path, help="standalone answer JSON object")
    args = parser.parse_args()
    if args.response:
        try:
            result = score(read_json(args.response))
        except (OSError, ValueError, RecursionError) as error:
            result = {"case_id": f"{TASK}/A01", "points": 0.0, "recordings_passed": 0,
                      "recordings_total": 7, "full_pass": False, "error": str(error)}
        print(json.dumps(result, indent=2, allow_nan=False))
    else:
        examples = read_json(Path(__file__).with_name("examples.json"))
        for example in examples:
            got = score(example["answer"])
            if not math.isclose(got["points"], example["points"], abs_tol=1e-9):
                raise SystemExit(f"FAIL expected {example['points']} got {got}")
            print(f"PASS {got['points']:.6f}/100: {example['why']}")


if __name__ == "__main__":
    main()
