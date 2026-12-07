# Security policy

## Reporting a vulnerability

Do not open a public issue containing an exploit, credentials, private data, or an unpatched vulnerability. Use GitHub's **Report a vulnerability** flow under the repository's Security tab when private vulnerability reporting is enabled. Otherwise contact the repository maintainers through a private channel already published on the repository profile.

Include affected versions, impact, reproducible steps, and any suggested mitigation. Do not include live secrets or personal data in the report.

## Security expectations

- Secrets are supplied through the environment or a secret manager and are never committed.
- Tool input is validated at the boundary; tools use narrow permissions and bounded execution.
- Untrusted model, browser, dataset, and file content is never treated as privileged instructions.
- Computer-use and remote-control features run only in isolated test environments.
- Dependencies are reviewed before adding or upgrading them.
- High-impact actions require human approval and an audit trail.

Security issues in HyperNix itself should be reported to [HyperNix-pip](https://github.com/trail-b1az3r/HyperNix-pip) through its own security process.
