# External installation and offline mode

## Main rule

> **The Hermes instance being changed must not install a full suite into itself while it is running, nor read this installation file.**  
> Installation is performed by an **external agent** chosen by the user — for example OpenCode, Codex, Cline, Claude Code or another agent already listed in `AGENTS_INVENTORY.md`. The kit and instructions remain outside `HERMES_HOME`; the target Hermes is off while files are written.

This avoids locked files, configuration read halfway through a change, an inconsistent gateway state and sessions that fail to see skills or tools.

---

## When to use this mode

Mandatory for:

- **Full Suite** installation;
- an update that changes many files inside `HERMES_HOME`;
- changes to Desktop, gateway, memory providers, plugins, MCPs, PATH or shared configuration;
- folder or profile migrations;
- installing packs that bring executables, services, dependencies or changes to `config.yaml`.

For an isolated Markdown skill, Hermes can normally discover it in the next session. Even so, if the skill brings binaries, services, PATH or configuration, treat it as an external installation.

---

## Required procedure

### 1. Choose the external installer

- [ ] The user selected the external agent:
- [ ] The agent is listed in `AGENTS_INVENTORY.md`.
- [ ] The agent has access only to the paths it needs.
- [ ] The agent received `EXTERNAL_INSTALLER_ONLY.md`, `MACHINE_PROFILE.md`, `INSTALL_STATE.md`, `DECISIONS.md` and, when applicable, `MIGRATION_AND_ROLLBACK.md`.

### 2. Stop the target Hermes

1. Save pending work and close the target Hermes Desktop.
2. Stop that Hermes' gateway/services, when present.
3. Confirm the active configuration, `HERMES_HOME`, environment variables, Desktop profile, shortcuts, autostart and scheduled tasks pointing at this installation.
4. Confirm no target Hermes process keeps files open inside `HERMES_HOME`.
5. Record the stopped state and any `AppData`/`ProgramData` exceptions in `INSTALL_STATE.md`.

**Do not kill processes blindly.** Identify the process and which profile/path it belongs to first.

### 3. Create a verifiable backup

Before writing, copy and verify at least:

- the full `HERMES_HOME` root and associated data when this is a migration;
- `config.yaml`;
- `.env` (without exposing it in logs or Git);
- `memories/`;
- existing `plugins/`, `skills/`, `desktop-plugins/` and `tui-widgets/`;
- state files the change could affect.

Record the backup path and verification in `INSTALL_STATE.md`.

### 4. Install in blocks

- Apply only the level approved in `MACHINE_PROFILE.md`.
- Skills **do not ship inside the kit**: download each one from its exact recorded source, confirm it exists and perform the security review before installing.
- Do not install optional modules that were not ticked.
- After each block, record sources, changed files, versions, commands and results.
- If an error occurs, stop, preserve the error and do not move to the next block.

### 5. Validate while target Hermes is closed

- validate syntax/configuration;
- check executables and dependencies;
- confirm paths and permissions are what was expected;
- validate `hermes-self-update-guard` before enabling it;
- confirm no secrets were written into kit files or logs.

### 6. Restart in a controlled manner

1. Start the gateway, if present.
2. Confirm health and expected tools.
3. Open the Desktop.
4. Confirm that a request such as "Install the Hermes Full Suite" returns the `hermes-self-update-guard` block message.
5. Open a new session and test one real capability of each installed module.
6. Mark the phase complete only after the real tests pass.

---

## External installer limits

- It does not copy conversations, sessions, `auth.json`, browser profiles or tokens from another agent into Hermes.
- It does not change provider/model, permissions, remote integrations or autostart without a recorded decision.
- It does not install everything merely because "Full Suite" was selected: it respects the portable catalog, verified dependencies and exclusions.
- It does not declare success without validating after the restart.

---

## Recovery

If validation fails after the restart:

1. stop the target Hermes again;
2. read the error and identify the cause before changing anything;
3. restore only the affected component from the backup, if needed;
4. validate again;
5. record the blocker in `DECISIONS.md`.
