# Boundary between target Hermes and installer

## Kit's absolute rule

> **Installation files are not working files for the target Hermes.**  
> Never copy this kit, `EXTERNAL_INSTALLER_ONLY.md`, installation scripts or catalogues into `HERMES_HOME`, a target Hermes workspace, or a folder the Desktop uses as its working directory.

The target Hermes receives only the final approved files after it is closed. It does not read installation instructions, download skills or schedule installation tasks.

## How it works

1. The kit stays in a folder **outside** the target Hermes installation.
2. An external agent is opened independently and explicitly instructed to read `EXTERNAL_INSTALLER_ONLY.md`.
3. The external agent stops the target Hermes, creates a backup and installs `01-Installer/hermes-self-update-guard` first.
4. Only then does it install the approved modules/level.
5. The external agent starts the target Hermes and confirms that self-installation/update requests return a block.
6. The user tests the new Hermes; future installations or updates continue to be done by the external agent while target Hermes is off.

## Self-update guard

`hermes-self-update-guard` is installed externally before the target Hermes first starts. When a user asks it to install, update, migrate or reconfigure its own suite, the guard returns an error and directs them to an external agent.

The guard also blocks normal write routes into `HERMES_HOME` and mutating Hermes commands. It is not a barrier against someone with direct Windows access; the intended safeguard here is operational: the running Hermes refuses to perform its own installation.

## Forbidden

- Do not create an installation `AGENTS.md` inside `HERMES_HOME`.
- Do not open the target Hermes in the kit folder.
- Do not ask the target Hermes to close and leave a background job continuing the installation.
- Do not use cron, scheduled tasks, autostart or hidden scripts to bypass the external boundary.
- Do not restart the target Hermes before external validation finishes.
