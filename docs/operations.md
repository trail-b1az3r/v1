# Operations and deployment

## Runtime environments

Keep development, testing, staging, and production configuration separate. Use a dedicated service account and least-privilege filesystem/network permissions for deployed workloads.

Document each deployment target's supported Python, HyperNix, PyTorch, driver/runtime, and accelerator combination. Check that the deployment image includes the intended dependency lockfile and does not download model weights unexpectedly during startup.

## Startup and shutdown

- Validate configuration before accepting traffic or allocating accelerator memory.
- Perform lightweight dependency and device checks at startup; do not run a training job as a health check.
- Expose a liveness check for process health and a readiness check for required dependencies.
- Handle SIGTERM and cancellation; stop new work, finish or checkpoint current work when safe, and release resources.
- Put explicit timeouts and concurrency limits on jobs and tool invocations.
- Avoid logging prompts, user data, tokens, private paths, or full model inputs by default.

## Observability

Use structured logs and stable request/run identifiers. For model workloads, record non-secret configuration, step/epoch, loss, learning rate, gradient norm, throughput, memory, temperature, checkpoint identifier, and failure reason.

Use metrics for queue depth, latency, errors, cancellations, and resource utilization. Keep high-cardinality values and personal data out of metric labels.

## Data and artifacts

- Store datasets and weights in controlled artifact/object storage, not the application source directory.
- Verify checksums and maintain a manifest for each artifact.
- Apply explicit access controls and retention rules.
- Back up metadata and known-good checkpoints before destructive maintenance.
- Test restore procedures, not only backup creation.
- Clean temporary artifacts with an allowlisted path and a dry-run preview.

## Release and rollback

Publish immutable versioned artifacts. Promote a release only after tests, compatibility checks, security review, and a smoke test pass. Maintain a known-good package/model/service version and document the rollback command before deployment.

Deployment, publication, and data deletion are explicit operational actions and must not run automatically as a side effect of CI.
