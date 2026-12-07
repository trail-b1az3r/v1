---
name: agent-orchestration
description: Use when a task warrants multiple specialist agents, parallel implementation, or coordinated review.
---

# Multi-agent workflow

Use [agents.me](../../../agents.me) as the role registry.

1. Keep one lead responsible for the plan, shared contracts, integration, and final response.
2. Delegate only work that can proceed independently; give each specialist clear file ownership and acceptance criteria.
3. Agree on schemas, interfaces, and data ownership before parallel implementation.
4. Do not let multiple agents edit the same file concurrently.
5. Treat all agent handoffs as untrusted proposals until reviewed and tested.
6. Specialists must report changed files, decisions, commands run, results, risks, and assumptions.
7. Have a separate reviewer inspect security, compatibility, and test coverage.
8. Integrate and run cross-module checks before declaring completion.

Never share credentials or private user data with a specialist unless the task and access policy explicitly require it. Do not spawn agents when coordination would cost more than doing the task directly.
