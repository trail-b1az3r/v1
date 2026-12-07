# Architecture and boundaries

## Default dependency direction

Keep the project organized around a small core and explicit adapters:

~~~text
CLI / UI / API
      |
      v
Application use-cases
      |
      +------> Domain / project logic
      |
      +------> HyperNix adapter ------> HyperNix-pip public API / CLI
      |
      +------> Tool boundary ---------> filesystem / browser / external systems
      |
      v
Structured results, logs, and tests
~~~

Domain logic should not import UI frameworks, open network connections, or start subprocesses. Put those effects at adapters or application entry points.

## Suggested layout

~~~text
src/hnx_project/
  __init__.py
  __main__.py
  cli.py
  hypernix.py
  tools.py
tests/
examples/
docs/
~~~

Rename `hnx_project` to the actual import package once the repository has a product name.

## Configuration

- Parse configuration once at the application boundary.
- Validate it before opening files, allocating a GPU, launching workers, or calling an API.
- Keep non-secret defaults in version control.
- Resolve secrets from environment variables or a secret manager; never log them.
- Record the effective non-secret experiment configuration with every model run.

## State and interfaces

- Prefer immutable inputs and explicit result objects.
- Give each mutable resource one owner.
- Use versioned schemas for persisted data and external tool contracts.
- Make retries safe through idempotency keys or explicit operation state.
- Keep model weights, datasets, logs, and transient caches outside the source tree.

## Architecture decisions

For a decision with long-lived consequences, add a short record under `docs/decisions/` with context, options, decision, and consequences. Do not create an ADR for every small implementation choice.
