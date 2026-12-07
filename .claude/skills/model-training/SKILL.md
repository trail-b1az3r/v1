---
name: model-training
description: Use for model architecture, data preparation, HyperNix training, checkpoint recovery, evaluation, or model publication tasks.
---

# Model and data workflow

1. Read [docs/model-development.md](../../../docs/model-development.md).
2. Establish data provenance, license/terms, privacy constraints, and the exact dataset revision before using data.
3. Inspect model config, tokenizer, checkpoint structure, and hardware budget before choosing a training plan.
4. Preserve the source checkpoint; write each run to a new output directory.
5. Record an immutable run config, versions, seeds, data manifest, and output location.
6. Start with a small pilot. Monitor loss, gradients, learning rate, VRAM, temperature, disk, and throughput.
7. Stop on non-finite values or unexplained instability. Preserve logs and state; do not automatically increase learning rate or blindly resume.
8. Validate that a checkpoint loads before promoting it. Keep the last known-good checkpoint.
9. Evaluate on held-out data and document regressions and limitations.
10. Training, large downloads, and model publication require explicit user authorization.
