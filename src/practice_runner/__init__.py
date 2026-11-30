import argparse
import math
import subprocess
import sys
from pathlib import Path


def percentage(value: str) -> float:
    try:
        number = float(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "coverage threshold must be a number"
        ) from error
    if not math.isfinite(number) or not 0 <= number <= 100:
        raise argparse.ArgumentTypeError("coverage threshold must be between 0 and 100")
    return number


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run pytest and export coverage")
    parser.add_argument("--source", default="practice_runner")
    parser.add_argument("--min-coverage", type=percentage, default=80.0)
    parser.add_argument("--output", type=Path, default=Path("reports"))
    parser.add_argument("tests", nargs="*", default=["tests"])
    args = parser.parse_args(argv)
    args.output.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable,
        "-m",
        "pytest",
        f"--cov={args.source}",
        "--cov-report=term-missing",
        f"--cov-report=html:{args.output / 'html'}",
        f"--cov-report=json:{args.output / 'coverage.json'}",
        f"--cov-fail-under={args.min_coverage}",
        "--",
        *args.tests,
    ]
    return subprocess.run(command, check=False).returncode
