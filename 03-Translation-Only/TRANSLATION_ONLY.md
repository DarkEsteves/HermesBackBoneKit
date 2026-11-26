# PT-PT translation only

Quick path for anyone who **already has Hermes installed** and only wants the European Portuguese interface.

This option **installs no** skills, MCPs, plugins, extra memory, guard or automations. It copies no personal data, credentials or configuration from another machine.

> **It is temporary:** this overlay exists until PT-PT becomes official in the app. When that happens, use Hermes' official translation and stop using this file.
>
> **Exclusive option:** if this guide was selected in the profile, **ignore every other option in the kit** — profiles, inventories, skill levels, phases 00–07, external agents and `EXTERNAL_INSTALLER_ONLY.md`. Nothing else needs filling in and the final declaration does not need signing.

## Before you start

1. Confirm Hermes already opens and works.
2. Find the Hermes folder (`HERMES_HOME`). On Windows, check the `HERMES_HOME` environment variable. If it is not set, the folder is normally `%USERPROFILE%\.hermes`.
3. If `locales\pt.desktop.yaml` already exists, **compare first** — do not overwrite a translation the person has already edited.

## 3 steps

### 1. Copy the file

Copy `pt.desktop.yaml` (shipped next to this guide) to:

```text
<HERMES_HOME>\locales\pt.desktop.yaml
```

If the `locales` folder does not exist, create it.

### 2. Set the language

Open `<HERMES_HOME>\config.yaml` and confirm the `display` section contains `language: pt`:

```yaml
display:
  language: pt
```

If `display` already exists, adjust only that line inside it. Otherwise create the section. Change nothing else.

### 3. Restart the Desktop

Close Hermes Desktop and open it again. The interface should appear in European Portuguese.

## Validation

The overlay has 5,700 keys and was validated against the official English Desktop catalog: all 5,700 keys match.

If some text stays in English, those are keys not yet translated in that Hermes version. That is expected, not an installation error.

## Roll back

1. Delete `<HERMES_HOME>\locales\pt.desktop.yaml`.
2. In `config.yaml`, under `display`, set `language: en` again (or remove the `language` line).
3. Restart the Desktop.

## When the official translation arrives

1. Update Hermes to the version that includes the official PT translation.
2. Remove `<HERMES_HOME>\locales\pt.desktop.yaml`.
3. Choose the PT language in Hermes settings.
4. Restart and confirm the interface is in PT without the overlay.

## Limits

- This only replaces Desktop interface text. It does not translate model answers or skill content.
- It is not a core/TUI translation; those layers have their own files.
- It is not a security bypass: if you already installed `hermes-self-update-guard`, ask the external agent to do these steps instead of asking Hermes itself.
