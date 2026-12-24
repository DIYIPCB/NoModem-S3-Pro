"""Compare a Rev C KiCad Gerber job with a proposed fabrication order."""
import argparse
import json
import math
from pathlib import Path

DEFAULT_JOB = Path(__file__).resolve().parents[1] / "fabrication/NoModem-S3-Pro-job.gbrjob"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", nargs="?", type=Path, default=DEFAULT_JOB)
    parser.add_argument("--revision", default="C", help="expected ProjectId.Revision")
    parser.add_argument("--finish", default="ENIG", help="expected Finish")
    parser.add_argument("--copper", type=float, nargs=4, default=[35, 18, 18, 35],
                        help="nominal copper in µm from top to bottom (±1 µm for rounding)")
    parser.add_argument("--dielectric", type=float, nargs=3,
                        help="three dielectric thicknesses in µm from the fabricator")
    args = parser.parse_args()
    expected = args.copper + (args.dielectric or [])
    if not all(math.isfinite(x) and x > 0 for x in expected):
        parser.error("expected thicknesses must be finite and positive")

    try:
        job = json.loads(args.job.read_text(encoding="utf-8-sig"))
        specs = job["GeneralSpecs"]
        layers = [row for row in job["MaterialStackup"]
                  if row["Type"] in ("Copper", "Dielectric")]
        actual = [1000 * float(row["Thickness"]) for row in layers]
        revision = specs["ProjectId"]["Revision"]
        finish = specs["Finish"]
        count = specs["LayerNumber"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(f"cannot read {args.job.name} as a KiCad Gerber job ({error})")

    if count != 4 or [row["Type"] for row in layers] != ["Copper", "Dielectric"] * 3 + ["Copper"]:
        parser.error("expected four copper layers separated by three dielectrics")
    if not all(math.isfinite(x) and x > 0 for x in actual):
        parser.error("invalid job thickness")

    failed = False
    for name, value, target in (("Revision", revision, args.revision),
                                ("Finish", finish, args.finish)):
        if value != target:
            print(f"{name} = {value!r}, expected {target!r}")
            failed = True

    for name, values, targets, tolerance in (
        ("Copper", actual[::2], args.copper, 1),
        ("Dielectric", actual[1::2], args.dielectric, 0.001),
    ):
        print(f"{name} (µm, top first) = {values}")
        if targets is None:
            print("Supply --dielectric with the agreed build-up to complete the comparison.")
            failed = True
        elif any(abs(a - b) > tolerance for a, b in zip(values, targets)):
            print(f"Expected {name.lower()} (µm) = {targets}")
            failed = True

    if not failed:
        print("Job metadata matches the supplied fabrication parameters.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
