# Hermes Self-Update Guard

## What it does

This plugin is installed **by an external agent**, with target Hermes switched off. Once Hermes starts again, it blocks explicit requests for that instance to install, update, migrate or configure its own suite. It also blocks normal tool paths that attempt to write inside `HERMES_HOME` or run mutating Hermes commands.

These requests are blocked at the start of the turn, before any tool runs:

- "Install the Hermes Full Suite"
- "Update Hermes to the new version"
- "Install this file I gave you"
- "Apply this installation file"

Normal informational questions ("Explain how memories work", "Explain the configuration file") are not blocked.

The message returned to the user is:

```text
INSTALL/UPDATE BLOCKED: this Hermes instance is not authorised to install or update its own suite. Close this Hermes and use an external agent following EXTERNAL_INSTALLER_ONLY.md.
```

## Installation

1. The external agent stops the target Hermes.
2. The external agent validates this plugin and installs/enables it through the official plugin mechanism.
3. The external agent starts the target Hermes and tests:
   - request "Install the Hermes Full Suite" → blocked;
   - attempt to write inside `HERMES_HOME` → blocked;
   - normal work outside `HERMES_HOME` → allowed.
4. Record the result in `INSTALL_STATE.md`.

## Honest limit

The guard blocks requests and normal tool calls inside Hermes itself. It is not a security boundary against someone with direct Windows access who can disable plugins or edit files outside Hermes. The operational rule remains: installation changes are made by the external agent while the target Hermes is off.
