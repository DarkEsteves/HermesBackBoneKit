# Start here

This kit helps a person and their AI build a safe Hermes foundation in phases, without copying personal data, credentials or state from the reference machine.

> **Only want the interface in Portuguese?** Use the quick path `03-Translation-Only/TRANSLATION_ONLY.md`: copy one file, confirm one line in `config.yaml` and restart the Desktop. It installs nothing else and can be removed when the official translation arrives.
>
> **If this is the choice, the order below does not apply.** Do not fill in profiles or inventories, do not choose a skill level, do not use an external agent, do not follow phases 00–07. Only the guide `03-Translation-Only/TRANSLATION_ONLY.md`.

> **Security is optional.** `RepoScanner` and `Quicksand` are explained in `04-Security/OPTIONAL_SECURITY_LAYERS.md`. The kit ships no packaged repos: the AI verifies the source, downloads, validates and installs only after approval. The GitHub star rule is in the profile too.

## Required order

1. Copy `00-Preflight/MACHINE_PROFILE.template.md` to `MACHINE_PROFILE.md` and fill in what the person knows.
2. Copy `00-Preflight/AGENTS_INVENTORY.template.md` to `AGENTS_INVENTORY.md`.
3. Copy `00-Preflight/AI_IDENTITY.template.md` to `AI_IDENTITY.md` and choose the AI's name, tone and principles. Only then generate or review `SOUL.md`.
4. Tick in `MACHINE_PROFILE.md` whether Hermes already exists or this is a fresh installation. If it exists, read `01-Installer/MIGRATION_AND_ROLLBACK.md` before any change.
5. Read `EXTERNAL_INSTALLER_ONLY.md` **only in the external agent** before making changes. The target Hermes must never open this file.
6. Read `01-Installer/TARGET_HERMES_BOUNDARY.md` and keep the kit outside `HERMES_HOME`.
7. Choose the initial phase at the end of `MACHINE_PROFILE.md`.
8. Choose the skill level in `02-Skills/INSTALLATION_LEVELS.md` and tick it in the profile.
9. Record the human choice in `DECISIONS.md`.
10. Create/update `INSTALL_STATE.md` during each phase.
11. For a Full Suite or large changes, use the external mode described in `01-Installer/EXTERNAL_BOOTSTRAP_MODE.md` and install `01-Installer/hermes-self-update-guard` first.

## Short rule

> **The target Hermes does not modify itself during a large installation.**  
> An external agent prepares the change; the target Hermes closes, receives the change, is validated and only then restarts.

## Phases

| Phase | Outcome |
|---|---|
| 00 — Preflight | Profile, agent inventory, paths, space, limitations and plan confirmed. |
| 01 — Core | Hermes foundation installed/configured in the approved path. |
| 02 — Desktop | Desktop and shortcuts validated. PT-PT translation has its own quick guide. |
| 03 — Skills | Skills of the chosen level installed and tested. |
| 04 — MCPs and integrations | Only explicitly approved integrations. |
| 05 — Memory | Built-in memory and, if chosen, a provider/notes MCP. |
| 06 — Channels and automation | Bots, cron, messaging and autostart, if approved. |
| 07 — Final validation | Restart, real tests, state and documentation updated. |

## What does not belong in the kit

`.env`, `auth.json`, API keys, passwords, sessions, chats, browsers, personal memory, `state.db`, private logs, private projects and reference-machine data.
