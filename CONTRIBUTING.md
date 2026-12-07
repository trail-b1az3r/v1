# Contributing

## Local setup

~~~bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
~~~

Choose a PyTorch build compatible with the target machine before installing HyperNix when you need a specific CUDA/ROCm/CPU wheel. Follow the current [HyperNix installation documentation](https://github.com/trail-b1az3r/HyperNix-pip).

## Before opening a pull request

- Explain the problem and expected behavior.
- Keep changes focused and avoid unrelated formatting churn.
- Add regression tests for changed behavior.
- Update documentation and examples for public interface changes.
- Run `ruff check .`, `ruff format --check .`, `mypy src`, `pytest -q`, and `python -m build` as appropriate.
- Do not include secrets, datasets, model weights, checkpoints, caches, or private logs.
- Include a migration note when a change breaks compatibility.

## Commit and review

Use concise imperative commit subjects. Pull requests should include a summary, test plan, risk notes, and any related issue. A reviewer should be able to reproduce the reported checks.

## Model and data contributions

For model/data changes, document the exact configuration, seed, source datasets, license/terms, preprocessing, evaluation split, and output artifact location. Do not upload model weights or datasets unless publication was explicitly approved and their terms have been checked.
