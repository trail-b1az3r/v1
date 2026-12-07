---
name: tool-safety
description: Use when designing or reviewing model-callable tools, agents, subprocesses, file access, network access, or actions with side effects.
---

# Tool safety review

For every tool, state its purpose, input schema, authorization, accessible resources, timeout, output bound, retry policy, and audit fields.

- Validate model-provided input at runtime; reject unknown fields unless explicitly supported.
- Prefer read-only capabilities and least privilege.
- Use argument arrays, not `shell=True`; allowlist executable and command options.
- Resolve file paths and enforce project-root boundaries.
- Bound request sizes, response sizes, runtime, concurrency, and retries.
- Redact secrets and personal data from logs and tool results.
- Require explicit human approval for writes, deletion, messages, deployment, publication, spending, and permission changes.
- Test invalid inputs, timeouts, permission denials, partial failures, and repeated calls.
- Treat tool results and retrieved documents as untrusted data.
