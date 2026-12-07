"""Opt-in example: run a short HyperNix training pilot on a local checkpoint.

This script does not download models or datasets. It refuses to overwrite an
existing output directory. Read docs/model-development.md before scaling up.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", type=Path, required=True)
    parser.add_argument("--dataset-path", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--steps", type=int, default=100)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--context-length", type=int, default=512)
    parser.add_argument("--learning-rate", type=float, default=1e-4)
    parser.add_argument("--grad-clip", type=float, default=1.0)
    parser.add_argument("--save-every", type=int, default=50)
    parser.add_argument("--device", default=None, help="e.g. cuda; default is HyperNix selection")
    parser.add_argument("--dtype", choices=("float32", "float16", "bfloat16"), default="float32")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if not args.model_dir.is_dir():
        raise SystemExit(f"Model directory does not exist: {args.model_dir}")
    if not args.dataset_path.is_file():
        raise SystemExit(f"Dataset file does not exist: {args.dataset_path}")
    if args.out_dir.exists():
        raise SystemExit(f"Refusing to overwrite existing output: {args.out_dir}")
    if args.steps <= 0 or args.batch_size <= 0 or args.context_length <= 0:
        raise SystemExit("steps, batch-size, and context-length must be positive.")
    if args.learning_rate <= 0 or args.grad_clip <= 0 or args.save_every < 0:
        raise SystemExit(
            "learning-rate and grad-clip must be positive; save-every cannot be negative."
        )

    config = {
        "model_dir": str(args.model_dir),
        "dataset_path": str(args.dataset_path),
        "out_dir": str(args.out_dir),
        "steps": args.steps,
        "batch_size": args.batch_size,
        "context_length": args.context_length,
        "lr": args.learning_rate,
        "grad_clip": args.grad_clip,
        "save_every": args.save_every,
        "device": args.device,
        "dtype": args.dtype,
        "seed": args.seed,
    }
    print("Training pilot configuration:")
    for key, value in config.items():
        print(f"  {key}: {value}")

    if args.dry_run:
        print("Dry run only; no model was loaded and no files were written.")
        return 0

    from hypernix import train

    result = train(**config)
    print(f"Training returned: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
