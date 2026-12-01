# Start here

This kit helps a person and their AI build a safe Hermes foundation in phases, without copying personal data, credentials or state from the reference machine.

> **Only want the interface in Portuguese?** Use the quick path `03-Translation-Only/TRANSLATION_ONLY.md`: copy one file, confirm one line in `config.yaml` and restart the Desktop. It installs nothing else and can be removed when the official translation arrives.
>
> **If this is the choice, the order below does not apply.** Do not fill in the profile or identity worksheet, do not select skills and do not follow the installation phases. Only use `03-Translation-Only/TRANSLATION_ONLY.md`.

> **Security is optional.** `RepoScanner` and `Quicksand` are explained in `04-Security/OPTIONAL_SECURITY_LAYERS.md`. The kit ships no packaged repos: the AI verifies the source, downloads, validates and installs only after approval. See the profile for the GitHub star preference.

## Required order

Review the [working rules](00-Preflight/WORKING_RULES.md) in the editor or on disk. They are separate from the machine’s choices and the assistant’s SOUL.

1. Open the desktop editor and complete the **Machine profile**, **Identity**, **SOUL** and **Working rules** tabs. Save each tab before moving to another.
2. In the profile, choose whether Hermes already exists or this is a fresh installation. If it exists, read `01-Installer/MIGRATION_AND_ROLLBACK.md` before any change.
3. Keep the kit outside `HERMES_HOME` and read `01-Installer/TARGET_HERMES_BOUNDARY.md`.
4. Choose the authorised scope and, if wanted, approve relevant skills individually in the profile.
5. Record human decisions in `DECISIONS.md` and technical progress in `INSTALL_STATE.md`.
6. For large changes, close the target Hermes and use the offline procedure in `01-Installer/EXTERNAL_BOOTSTRAP_MODE.md`.

## Short rule

> **The target Hermes does not modify itself during a large installation.**  
> An independent installation process prepares the change; the target Hermes closes, receives the change, is validated and only then restarts.

## Phases

| Phase | Outcome |
|---|---|
| 00 — Preflight | Profile, paths, space, limitations and plan confirmed. |
| 01 — Core | Hermes foundation installed/configured in the approved path. |
| 02 — Desktop | Desktop and shortcuts validated. PT-PT translation has its own quick guide. |
| 03 — Skills | Only individually approved skills installed and tested. |
| 04 — MCPs and integrations | Only explicitly approved integrations. |
| 05 — Memory | Built-in memory and, if chosen, a provider/notes MCP. |
| 06 — Channels and automation | Bots, cron, messaging and autostart, if approved. |
| 07 — Final validation | Restart, real tests, state and documentation updated. |

## What does not belong in the kit

`.env`, `auth.json`, API keys, passwords, sessions, chats, browsers, personal memory, `state.db`, private logs, private projects and reference-machine data.
