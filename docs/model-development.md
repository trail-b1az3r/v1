# Model and data development

Model work needs reproducible inputs, bounded experiments, measurable quality, and a safe recovery path. A training script that starts is not proof that a run is healthy.

## Dataset provenance

For every source, record:

- canonical dataset name and source URL or revision;
- access date and the exact subset/configuration used;
- original license and terms of use, including attribution requirements;
- any consent, privacy, retention, or redistribution restrictions;
- preprocessing, filtering, deduplication, and transformations;
- shard identifiers, counts, checksums, and the final mixture weights.

Never infer that an unlicensed dataset is public domain, freely redistributable, or eligible for a new license. Preserve the original terms and attribution. Have a qualified reviewer assess unclear terms before training or publishing.

Keep raw, normalized, filtered, and tokenized datasets separate. Make each transformation reproducible and avoid silently overwriting source data.

## Experiment definition

Before a run, capture:

- model architecture/configuration and tokenizer revision;
- HyperNix, Python, PyTorch, CUDA/ROCm, driver, and dependency versions;
- hardware model, VRAM, device mapping, and precision;
- dataset manifest, token count, sampling method, and sequence length;
- seed, optimizer, learning rate, scheduler, batch size, accumulation, clipping, warmup, and total steps;
- checkpoint frequency, output location, and expected disk usage;
- evaluation datasets and the baseline to beat.

Use a small model/data pilot before scaling. Match the model to the amount and quality of data; the largest configuration that fits in VRAM is not automatically the best choice.

## Stability and recovery

- Start from a known-good checkpoint and preserve the original unchanged.
- Use a conservative pilot configuration and record the exact effective settings.
- Track loss, learning rate, gradient norm, throughput, memory, temperature, and skipped/failed steps.
- Fail fast on NaN/Inf loss, non-finite gradients, corrupted batches, or unexpected memory growth.
- Use gradient clipping where appropriate; verify the clipping threshold is applied by the actual training loop.
- Save checkpoints at a cadence that limits lost work. Validate that checkpoints can be loaded before relying on them.
- Promote a new checkpoint only after validation; keep the previous known-good checkpoint until promotion succeeds.
- Avoid blind automatic retries. On instability, stop, preserve logs and state, diagnose the cause, and resume from the last verified checkpoint with an explicitly reviewed change.

A checkpoint should include or point to its configuration, tokenizer, data manifest, code revision, and optimizer/scheduler state when the training system supports it.

## Evaluation

Do not use training loss alone as the success criterion. Maintain a held-out set that is not used for training or tuning. Check for contamination, memorization, regressions, safety failures, and behavior on the intended task.

For models with multiple capabilities, use a small stable regression suite plus targeted evaluations for the new behavior. Report confidence limits or run-to-run variation when comparing small gains.

## Resource management

- Check `hnx doctor` and `hnx devices` before reserving a GPU.
- Estimate weights, gradients, optimizer states, activations, and KV/cache requirements—not just parameter storage.
- Do not silently fall back from a requested GPU run to CPU.
- Set explicit disk budgets and keep large artifacts out of Git.
- Provide a cancellation path and avoid leaving orphaned workers.
- Record environment and resource usage with the run.

## Publication checklist

Before publishing a model or dataset, confirm rights to distribute all included material, review model and dataset cards, remove private or identifying content as appropriate, scan for secrets, verify checksums and reproducibility, and document limitations. Publication is an explicit release action, not a side effect of training.
