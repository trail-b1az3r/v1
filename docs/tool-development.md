# Tool and agent integration

A tool is a privileged boundary between model-generated intent and real effects. Model output is not a security boundary; validate every request in ordinary application code.

## Tool contract

Every tool should define:

- one narrow purpose and a stable name;
- a strict input schema with types, bounds, enums, and explicit required fields;
- a typed result schema, including error cases;
- an authorization policy and the resources it may access;
- timeouts, output-size limits, and retry rules;
- idempotency behavior for operations that may be retried;
- audit fields that do not contain secrets.

Reject unknown fields unless forward compatibility is deliberately designed. Validate again inside the tool implementation; do not rely only on the model or SDK schema.

## Execution boundaries

- Use an explicit executable allowlist and argument arrays; never pass model-directed strings to `shell=True`, `eval`, or a command interpreter.
- Give each tool a fixed working directory and minimal filesystem permissions.
- Resolve paths before opening them and ensure they remain under an approved root.
- Limit file size, response size, execution duration, concurrency, and network destinations.
- Use TLS and validate remote endpoints. Do not follow untrusted redirects into internal/private networks.
- Redact tokens, authorization headers, cookies, and personal data from logs.
- Return structured errors; never leak environment variables, stack traces, local paths, or raw credential-bearing responses to the model.

## Read / write tiers

1. **Read-only:** listing, bounded reads, metadata, diagnostics. Prefer this tier for agent exploration.
2. **Reversible write:** create a draft, edit a sandbox file, stage a change. Keep a diff and a rollback path.
3. **External or irreversible action:** delete, publish, send, deploy, spend money, change permissions, or operate a real desktop. Require a human approval step with a clear preview.

An allowlisted tool is not automatically safe. Confirm that its parameters cannot escape the intended boundary.

## Reliability

- Use explicit timeouts and cancellation.
- Retry only transient failures, with bounded backoff and a finite retry budget.
- Make repeated requests safe with idempotency keys or operation state.
- Keep each tool invocation small and observable.
- Verify the postcondition after a write instead of trusting a success-shaped response.
- Test invalid arguments, permission failures, timeouts, partial results, and retries.

## Example

The starter's `safe_read_text` helper in `src/hnx_project/tools.py` demonstrates a read-only file tool confined to a project root. It rejects absolute paths, traversal outside the root, non-files, and files above the size limit. It is a small teaching example, not a complete sandbox for untrusted code execution.
