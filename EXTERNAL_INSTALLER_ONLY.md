# Instructions for the external installer

## Role

This file is **exclusive to the independent installation process**. Do not copy it to `HERMES_HOME`, do not turn it into `AGENTS.md` and do not load it in the target Hermes.

This kit configures another person's Hermes without copying the reference user's personal installation. Work by phases, verify everything live and stop at authorised boundaries.

> **Exclusive exception:** if `MACHINE_PROFILE.md` has **"Quick option — PT-PT translation only"** ticked, **nothing in this file applies**. Do not open this file, do not follow phases, do not request a backup and do not start an independent installation process. The only guide is `03-Translation-Only/TRANSLATION_ONLY.md`.

## Stars and optional layers

- Always follow `MACHINE_PROFILE.md`: stars only if approved, security layers only if ticked.
- When cloning/downloading an approved repo, star the canonical repo with authenticated `gh`, confirm with `gh api -i /user/starred/<owner>/<repo>` → HTTP 204 and record it in `DECISIONS.md`. No clone, no star; a star is never removed.
- `RepoScanner` and `Quicksand` are **optional** and described in `04-Security/OPTIONAL_SECURITY_LAYERS.md`. The kit contains no repos: verify the source, download, validate and ask for authorisation before installing.
- A `DO NOT INSTALL` verdict informs the person; it is not authorisation to install nor an automatic veto.

## Sources of truth

Follow the editable [working rules](00-Preflight/WORKING_RULES.md) for general conduct. This document defines the external installation procedure; it does not define the assistant's personality or the user's choices.

1. `MACHINE_PROFILE.md` — goals, limits, starting situation and individually selected skills.
2. `02-Skills/SKILL_CATALOG.template.md` — candidate skills, exact sources and dependencies.
3. `INSTALL_STATE.md` — technical progress, versions, rollback copy, checks and blockers.
4. `DECISIONS.md` — human choices, approvals and deferred items.
5. `01-Installer/MIGRATION_AND_ROLLBACK.md` — mandatory when Hermes already exists; defines full copy, tests and removal authorisation.

## Critical execution rule

> For a **large installation** — or any change touching many files in `HERMES_HOME` — do not use the target Hermes to modify itself.
> Use an independently launched installation process chosen by the user, close the target Hermes, make a backup, install, validate and only then restart gateway/Desktop.

Read and follow `01-Installer/EXTERNAL_BOOTSTRAP_MODE.md` **and** `01-Installer/TARGET_HERMES_BOUNDARY.md` before an offline installation.

## Required flow

1. Start at Phase 00 unless the user has selected another boundary in `MACHINE_PROFILE.md`.
2. Detect the system, paths, space and prerequisites; do not guess. Also confirm the approved temporary-work folder and use its subfolders for staging, downloads and tests.
3. Before any relevant write, confirm the backup, active configuration/paths (`HERMES_HOME`, Desktop, gateway, shortcuts) and record unavoidable `AppData`/`ProgramData` exceptions in `INSTALL_STATE.md`.
4. Install only the individually selected and explicitly approved skills and modules.
5. Before downloading a skill, confirm its exact catalogued source, verify that it exists, apply the appropriate security review and request approval when installation has dependencies, binaries or services.
6. Install and validate `hermes-self-update-guard` as the target Hermes' first module, so later self-installation/update requests are blocked.
7. Validate after installation and after restart with real tests, not only `--help`.
8. Update `INSTALL_STATE.md` and `DECISIONS.md` before declaring a phase complete.

## Never do

- Never copy `.env`, `auth.json`, tokens, sessions, chats, browser profiles, personal memory or databases from the reference installation.
- Never overwrite an existing `SOUL.md`, rules, configuration or memory without comparing and asking for a decision.
- Never install every skill by default.
- Never declare success without confirming that gateway/Desktop restarted and that the relevant capability works.
- Never pass the ticked phase boundary without new explicit authorisation.
