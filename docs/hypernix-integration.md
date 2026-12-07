# HyperNix-pip integration

HyperNix-pip is the project's ML toolkit dependency. This guide describes the integration boundary and the public surfaces verified in the upstream repository when this template was prepared. Upstream APIs and package versions can change; check the installed version and current documentation before relying on a symbol.

## Compatibility and installation

The upstream `pyproject.toml` currently declares Python `>=3.12,<3.16` and the PyPI distribution name `hypernix`. This template mirrors that Python range and starts with `hypernix>=0.73.1`. Review the upstream release notes before tightening or raising the minimum version.

If a particular accelerator build is required, install the matching PyTorch wheel first, then install HyperNix. HyperNix's packaging notes explicitly call out this install order so pip does not replace a CUDA-specific wheel with a different one.

~~~bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip

# Install the PyTorch build appropriate to your machine, if required.
# Follow the current instructions at https://pytorch.org/get-started/locally/

# Then install this project and its HyperNix dependency.
python -m pip install -e ".[dev]"
~~~

Do not copy a CUDA wheel command from an old issue without checking the current PyTorch support matrix, driver, runtime, and GPU architecture.

## First diagnostics

Run these commands in the same environment used by the application:

~~~bash
python --version
python -m pip show hypernix torch
hnx doctor
hnx devices
hnx --help
~~~

The starter wrapper offers:

~~~bash
hnx-project status
hnx-project hypernix doctor
hnx-project hypernix devices
~~~

The wrapper calls an installed executable with an argument array and no shell. It does not add network access, install packages, or silently repair the environment.

## Stable integration rules

1. Keep HyperNix imports inside a small integration module or an explicit use-case.
2. Prefer public top-level exports and documented subsystem APIs.
3. Record the minimum tested HyperNix version and the tested Python/PyTorch/accelerator combination.
4. Pin or lock dependencies for reproducible deployments; update the pin deliberately after compatibility tests.
5. Treat optional extras as optional. Install only the HyperNix features the project uses.
6. Do not depend on private modules or undocumented flags without isolating them and recording the risk.
7. Test behavior against a CPU-only or mocked environment when possible; GPU tests should be separately marked and explicitly scheduled.

## Documented Python surfaces

The upstream training documentation currently demonstrates these public imports:

~~~python
from hypernix import HyperNixConfig, init_from_scratch, expand_checkpoint, train
~~~

A model configuration and a scratch checkpoint can be created with `HyperNixConfig` and `init_from_scratch`. `expand_checkpoint` warm-starts a larger checkpoint. `train` provides a small causal-LM training loop over a snapshot directory and text dataset.

The upstream model-training guide also documents the one-call recipe:

~~~python
from hypernix.training.instant_pot import brew

result = brew(
    {
        "model": "Qwen/Qwen2.5-0.5B",
        "data": "corpus.txt",
        "steps": 2000,
        "out": "./my-model",
    }
)
~~~

These are examples, not promises that every current release supports every argument unchanged. Confirm the installed version's API and run a small test before using them in a long job.

## Training API caution

The upstream guide describes the minimal `hypernix.train` loop as suitable for smoke tests, short continued-pretraining runs, and small fine-tunes; for serious distributed training it points readers toward mature frameworks such as Accelerate, torchtune, or Nanotron. Choose the training stack to fit the workload.

The example in [examples/train_existing_checkpoint.py](../examples/train_existing_checkpoint.py) is opt-in. It will not run during import, test discovery, or CI. It refuses to overwrite an existing output directory and defaults to a short pilot.

## Version / compatibility record

Add a table to the consuming project's README or release docs:

| HyperNix | Python | PyTorch | Accelerator | Tests |
|---|---|---|---|---|
| e.g. 0.73.x | 3.12 | Record exact build | CPU / CUDA / MPS | Unit + integration |

Do not use a version range as a substitute for a tested compatibility record.
