"""Local entry point for visible-block training v1."""

import argparse
from importlib import import_module
import sys


BACKENDS = {
    "smoke": "training.visible_block_capture",
    "capture": "training.visible_block_capture",
    "resume": "training.visible_block_capture",
    "status": "training.visible_block_capture",
    "audit": "training.visible_block_audit",
    "incumbent": "benchmark.visible_block_source_pilot",
    "pilot": "training.visible_block_reader_pilot",
    "train": "training.visible_block_reader",
    "evaluate": "training.visible_block_evaluate",
}


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    parser = argparse.ArgumentParser(
        description="Capture, train, and evaluate the local Java 26.3 visible-block experiment.",
        usage="%(prog)s {smoke,capture,resume,status,audit,incumbent,pilot,train,evaluate} [options]",
    )
    parser.add_argument("mode", choices=BACKENDS)
    if not args or args[0] in {"-h", "--help"}:
        parser.print_help()
        return 0
    mode = parser.parse_args(args[:1]).mode
    # Each backend parses its own options, including mode-specific help.
    if mode == "audit":
        return import_module(BACKENDS[mode]).main(args[1:])
    if mode in {"train", "evaluate", "incumbent", "pilot"}:
        from runtime.mode import image_only

        with image_only():
            return import_module(BACKENDS[mode]).main(args[1:] if mode in {"incumbent", "pilot"} else args)
    return import_module(BACKENDS[mode]).main(args)


if __name__ == "__main__":
    raise SystemExit(main())
