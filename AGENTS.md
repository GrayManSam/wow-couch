# Engineering instructions — wow-couch

Shared entry point for every coding agent (Claude Code, Antigravity/Gemini, Codex, Grok).
Agent-specific overlays (`CLAUDE.md`, `GEMINI.md`) only add deltas for that agent.

Before making changes, read this file and `README.md` (if present), and check `git status`.

## Scope & Stack
- **Purpose:** Couch/TV gaming setup for World of Warcraft on Linux (GNOME extension, PipeWire, EasyEffects, headset, controller profiles).
- **Stack:** Shell scripts (`install.sh`, `bin/`), `gnome-extension/`, `pipewire/`, `easyeffects/`, `addons/`.

## Non-negotiables
- Smallest testable change; verify before handing back.
- Never commit secrets, `.env` files, credentials, or local machine state.
- Never weaken checks or force-push to `main`/`master`.

## Commands
- Shell check: `bash -n install.sh`
- Keep user-local device configs and credentials out of git.

## Before handing back
Summary; files changed; checks run with results; open questions or risks.
