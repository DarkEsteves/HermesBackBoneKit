# Migration, backup copy and rollback

## Main rule

> If the person already has Hermes, the old installation is preserved in full until **two validations** occur:
> 1. the independent installation process completes technical tests;
> 2. the user tests the new Hermes and explicitly confirms they are satisfied.
> **Never delete the old installation automatically.**

---

## Starting modes

### A. Hermes already exists — apply the new foundation

1. Discover and record every active path: `HERMES_HOME`, configuration, `.env`, Desktop/user-data profile, gateway, shortcuts, autostart, tasks and integrations.
2. Create a complete, dated and verifiable copy of the old installation and the associated data needed to restore it.
3. By default, prepare the new Hermes in a separate path. Do not alter the old copy while building the new one.
4. Install, start and test the new Hermes through the independent installation process.
5. Ask the user to open and test the new Hermes on the tasks that matter to them.
6. Keep the old copy until the user writes explicit authorisation for removal.

### B. Hermes does not yet exist — fresh installation

1. Confirm there is no hidden active installation in old paths or `AppData`.
2. Record in the state file that this is a fresh installation.
3. Install in the approved base path.
4. Create the initial backup after the base configuration is validated.

---

## What the old copy must preserve

The local rollback copy must include, where they exist:

- the complete `HERMES_HOME` root;
- `config.yaml` and `.env` — only in protected local storage, never in Git, logs or the kit itself;
- `skills/`, `plugins/`, `desktop-plugins/`, `tui-widgets/`, skins and pets;
- memory, sessions, history/state and logs needed to resume;
- the Desktop/user-data profile;
- gateway, launchers, shortcuts, autostart and scheduled-task references.

The AI must calculate/verify that the copy is complete before starting to change the new installation.

---

## The two acceptance gates

### Gate 1 — technical

The independent installation process confirms:

- the new Hermes starts from the correct paths;
- gateway/Desktop work, if installed;
- configuration, language, provider, skills and selected modules pass the relevant tests;
- there are no unexpected active references to the old installation;
- rollback is possible and the copy path was verified.

### Gate 2 — user

The user tests the new Hermes and confirms, in plain language:

- [ ] It opens correctly;
- [ ] Conversations work;
- [ ] The chosen capabilities work;
- [ ] The expected data/configuration is present;
- [ ] I am satisfied and authorise moving forward;
- [ ] **I authorise deleting the old copy/installation.**

Only the last checkbox allows removal. The earlier checkboxes are not permission to delete anything.

---

## Removing the old installation

Before deleting:

1. Show the user the exact path and size of the old copy.
2. Confirm the explicit removal authorisation is recorded in `DECISIONS.md`.
3. Confirm one final time that no process, shortcut, gateway or task points at the old installation.
4. Delete only the approved path, never a generic parent folder.
5. Record the removal and confirm the new Hermes is still functional.

If the user does not grant authorisation, the old copy remains preserved.
