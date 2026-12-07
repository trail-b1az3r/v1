# References and attribution

This template adapts general engineering patterns from the following material. It does not copy third-party source files or vendor their implementations.

## Agent project structure

- [OpenAI Agents Python — AGENTS.md](https://github.com/openai/openai-agents-python/blob/f20aa40f56ec374841dfe6e4f3d6118c8e32fb2b/AGENTS.md) — contributor onboarding, repository map, local checks, tests, and PR expectations.
- [OpenAI Agents Python — CLAUDE.md](https://github.com/openai/openai-agents-python/blob/f20aa40f56ec374841dfe6e4f3d6118c8e32fb2b/CLAUDE.md) — directs Claude Code to the repository-wide AGENTS.md.
- [josix/awesome-claude-md complex-projects scenario](https://github.com/josix/awesome-claude-md/blob/main/scenarios/complex-projects/openai_openai-agents-python/README.md) — an index entry explaining why the OpenAI Agents repository is useful as an example of complex-project agent onboarding.

## Computer and browser automation

- [Anthropic Claude Quickstarts — computer-use-best-practices](https://github.com/anthropics/claude-quickstarts/tree/main/computer-use-best-practices) — an educational reference for explicit tools, preflight checks, safe browser-only onboarding, and trajectory inspection. Its README cautions that direct desktop control should be isolated in a disposable VM.
- [Anthropic Claude Quickstarts — computer-toolset](https://github.com/anthropics/claude-quickstarts/tree/main/computer-toolset) — a minimal Python/TypeScript toolset example and driver. Its README warns that screen content influences model actions and recommends a sandboxed desktop and localhost-only VNC.

## HyperNix

- [HyperNix-pip repository](https://github.com/trail-b1az3r/HyperNix-pip)
- [HyperNix model-training guide](https://github.com/trail-b1az3r/HyperNix-pip/blob/main/docs/subsystems/train/pages/Model-Training-Guide.md)
- [HyperNix training API guide](https://github.com/trail-b1az3r/HyperNix-pip/blob/main/docs/subsystems/train/pages/Training.md)
- [HyperNix CLI reference](https://github.com/trail-b1az3r/HyperNix-pip/blob/main/docs/subsystems/hyped-pro-core/pages/CLI.mdxl)

Upstream package version, API behavior, safety advisories, and supported hardware can change. Treat these links as starting points and verify the current release before shipping an integration.
