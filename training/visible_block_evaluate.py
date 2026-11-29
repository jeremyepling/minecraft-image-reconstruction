"""Prepare source-only evidence, run the frozen reader, and score the decoded builds."""

import argparse
from hashlib import file_digest
import json
import os
from pathlib import Path
import subprocess
import sys


SCORER = "benchmark.visible_block_training_score"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("evaluate",))
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--capture-root", type=Path, help="Folder containing the frozen capture plan")
    source.add_argument("--baseline", type=Path, help="Reuse an existing fixtures.json and source baseline")
    parser.add_argument("--split", choices=("validation", "test"), default="validation",
                        help="Defaults to development validation. Select test only for a reviewed frozen fit.")
    parser.add_argument("--case", action="append", default=[], help="An explicit frame ID from the chosen capture split")
    parser.add_argument("--model", required=True, type=Path, help="Directory containing reader.pt and frozen.json")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--scoring-python", default=sys.executable, help="Python with OpenCV and the pinned ONNX runtime")
    parser.add_argument("--scoring-dependencies", action="append", default=[], type=Path,
                        help="Prepend a directory to the scorer's PYTHONPATH. Repeat for each dependency.")
    parser.add_argument("--model-root", type=Path, help="Folder containing the two baseline ONNX weights")
    parser.add_argument("--atlas", type=Path, help="Prepared Java 26.3 atlas directory")
    parser.add_argument("--workers", default=1, type=int)
    args = parser.parse_args(argv)
    if args.workers < 1:
        parser.error("--workers must be positive")
    if args.case and args.baseline:
        parser.error("--case requires --capture-root")
    frozen = args.model / "frozen.json"
    checkpoint = args.model / "reader.pt"
    if not frozen.is_file() or not checkpoint.is_file():
        parser.error(f"Missing frozen configuration or checkpoint in {args.model}")
    with checkpoint.open("rb") as stream:
        checkpoint_digest = file_digest(stream, "sha256").hexdigest()
    freeze = json.loads(frozen.read_bytes())
    if freeze.get("checkpoint_sha256") != checkpoint_digest:
        parser.error(f"Checkpoint digest does not match {frozen}")

    args.out.mkdir(parents=True, exist_ok=True)
    baseline = args.baseline or args.out / "baseline"
    proposals = args.out / "proposals.json"
    scores = args.out / "scores"
    if scores.exists():
        parser.error(f"Use a new --out for another score: {scores}")
    environment = os.environ.copy()
    environment["MCIR_IMAGE_ONLY"] = "1"
    if args.scoring_dependencies:
        paths = [str(path.resolve()) for path in args.scoring_dependencies]
        if environment.get("PYTHONPATH"):
            paths.append(environment["PYTHONPATH"])
        environment["PYTHONPATH"] = os.pathsep.join(paths)
    if args.model_root:
        environment["MINECRAFT_MOGE_ONNX"] = str(args.model_root / "moge-2-vits.onnx")
        environment["MINECRAFT_DEPTH_ONNX"] = str(args.model_root / "depth-v2-small-uint8.onnx")
    if args.atlas:
        environment["MCIR_PREPARED_ATLAS_26_3"] = str(args.atlas)

    if args.capture_root:
        command = [
            args.scoring_python, "-m", SCORER, "make-fixtures", "--capture-root", args.capture_root,
            "--baseline", baseline, "--split", args.split, "--frozen-receipt", frozen,
        ]
        for case in args.case:
            command.extend(("--case", case))
        subprocess.run(command, env=environment, check=True)
    subprocess.run(
        [args.scoring_python, "-m", SCORER, "prepare", "--baseline", baseline, "--workers", str(args.workers)],
        env=environment, check=True,
    )
    if "pilot_source_sha256" in freeze:
        from training.visible_block_reader_pilot import main as reader

        operation = "predict"
    else:
        from training.visible_block_reader import main as reader

        operation = "evaluate"
    exit_code = reader([operation, "--model", str(args.model), "--baseline", str(baseline), "--out", str(proposals)])
    if exit_code:
        return exit_code
    subprocess.run(
        [args.scoring_python, "-m", SCORER, "compare", "--baseline", baseline, "--proposals", proposals,
         "--out", scores, "--frozen-receipt", frozen, "--workers", str(args.workers)],
        env=environment, check=True,
    )
    print(scores / "summary.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
