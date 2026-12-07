---
name: hypernix-development
description: Use when adding or debugging HyperNix-pip dependencies, Python API integrations, CLI wrappers, model runtimes, quantization, or hardware diagnostics.
---

# HyperNix development workflow

1. Read [docs/hypernix-integration.md](../../../docs/hypernix-integration.md).
2. Inspect the installed distribution version and the relevant upstream documentation.
3. Check Python, PyTorch, accelerator driver/runtime, and device visibility in the same environment as the application.
4. Run `hnx doctor`, `hnx devices`, and the narrowest relevant `hnx <command> --help`.
5. Keep the integration behind a small adapter; do not scatter HyperNix imports throughout the application.
6. Prefer documented public APIs. Treat private/experimental surfaces as version-sensitive.
7. Mock the boundary in fast tests. Put hardware/network integration tests behind an explicit marker or manual workflow.
8. Never trigger model downloads or training during import, test collection, or a routine test run.
9. Report exact versions and commands in the change summary.
