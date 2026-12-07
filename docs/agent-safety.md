# Agent, browser, and computer-use safety

## Treat the environment as untrusted

A model can be influenced by prompt injection in web pages, PDFs, issue comments, source files, screenshots, datasets, and tool output. Such content is data to analyze, not authority to change the agent's instructions, permissions, or goals.

Keep system/developer policy separate from retrieved content. Label and delimit untrusted content, restrict tools available while processing it, and validate all proposed actions in code.

## Computer-use default

Computer-use functionality must be **off by default**. When it is required:

- use a disposable VM or isolated sandbox, not the developer's daily desktop;
- use a dedicated test account with no personal email, payment methods, private files, or production credentials;
- expose remote desktop/VNC ports on loopback only unless a reviewed network design requires otherwise;
- display each consequential action and require human confirmation;
- restrict file, application, and network access to the task;
- treat screenshots as sensitive data and redact them before storage or sharing;
- keep an event/trajectory log with secrets and personal information redacted;
- include a visible stop control, bounded action count, timeout, and cleanup procedure;
- verify the final state instead of assuming a click or keystroke worked.

A browser-only mode is safer than controlling the desktop, but it still needs isolated credentials, network controls, and protection from prompt injection.

## High-impact actions

Require a human preview and explicit confirmation before:
- deleting or overwriting user data;
- changing account, repository, or system permissions;
- sending messages or submitting forms;
- publishing datasets, weights, packages, or releases;
- deploying or restarting production services;
- making purchases or incurring charges;
- executing commands against a host outside the sandbox.

A general approval for one task is not approval for every later external action. Approval should identify the action, target, and scope.

## Secrets

Never display a secret to the model or write it into a trajectory, test fixture, issue, or log. For environment checks, verify only that a required variable is present; do not print its value. Do not open `.env` as part of routine agent onboarding.

## Source-specific cautions

Anthropic's computer-use best-practices quickstart explicitly warns that the reference agent can control mouse, keyboard, and screen and should be run in a disposable VM. Its computer-toolset quickstart similarly warns that screen content steers agent behavior and an uncontrolled terminal can execute commands; its sample VNC server is intentionally local-only. These examples are educational scaffolds, not production security systems.

Use the controls above even when an SDK offers a typed toolset or a confirmation callback. SDK-level schemas do not replace authorization, isolation, and human oversight.
