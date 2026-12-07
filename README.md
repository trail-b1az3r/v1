# HyperNix Project Template

A reusable foundation for tools, models, agents, services, and applications built on [HyperNix-pip](https://github.com/trail-b1az3r/HyperNix-pip). This repository is configured as a GitHub template; use **Use this template** to start a new project.

## Included

- Python 3.12–3.15 package scaffold with HyperNix as a dependency.
- Shell-free adapter for the `hnx` / `hypernix` CLI.
- A read-only project-root-confined file tool.
- Opt-in model-training example, tests, CI, and contribution templates.
- `CLAUDE.md`, `AGENTS.md`, `agents.me`, and focused Claude Code skills.
- Guidance for model/data provenance, training stability, tool security, and computer use.

## Create a project

1. Use GitHub's **Use this template** action.
2. Rename `hnx_project` and update `pyproject.toml`, README metadata, license, and URLs.
3. Create a supported Python environment and install:

   ~~~bash
   python3.12 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   python -m pip install -e ".[dev]"
   ~~~

4. Verify the environment with `hnx doctor` and `hnx devices`.
5. Replace examples and add project-specific tests.

## Project types

| Type | Start here |
|---|---|
| CLI / developer tool | `src/hnx_project/cli.py` |
| Model / training project | `examples/train_existing_checkpoint.py` |
| Agent / tool project | `src/hnx_project/tools.py` |
| Service / API | `docs/architecture.md` |
| Research / experiments | `docs/model-development.md` |

## HyperNix

The package dependency is declared in `pyproject.toml`. Keep HyperNix-specific calls behind an adapter. See [HyperNix integration](docs/hypernix-integration.md) for installation order, the public API examples, and compatibility guidance.

~~~python
from hnx_project.hypernix import run_hypernix

result = run_hypernix(["doctor"], timeout=120)
print(result.stdout)
~~~

HyperNix currently declares Python `>=3.12,<3.16`. For accelerator-specific installs, choose the appropriate PyTorch build before installing HyperNix and follow current upstream instructions.

## Checks

~~~bash
pytest -q
ruff check .
ruff format --check .
mypy src
python -m build
hnx doctor
hnx devices
~~~

CI deliberately tests the starter without resolving HyperNix's heavyweight ML runtime dependencies. Perform the HyperNix integration check in a dedicated environment with the correct PyTorch build.

## Safety defaults

Never commit secrets, datasets, model weights, or private logs. Do not launch training, download large assets, publish artifacts, deploy, or control a real desktop during routine tests. Prefer read-only tools, dry runs, bounded inputs, timeouts, and explicit approvals for side effects.

See [Agent and computer-use safety](docs/agent-safety.md), [Security](SECURITY.md), and [Contributing](CONTRIBUTING.md).
