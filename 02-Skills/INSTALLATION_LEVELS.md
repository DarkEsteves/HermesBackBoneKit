# Skill installation levels

## Why levels exist

The reference installation has hundreds of skills, but it makes no sense to dump all of them onto every PC. Some are generic and portable; others require programs, hardware, accounts, external services or were created for personal projects.

**Skills are not shipped inside this kit.** The catalogue says which ones may be used; the external agent downloads each skill from its verified source, performs the necessary security review and installs it only after authorisation.

Each person chooses a level. The level determines **what the external installer may prepare**; it does not force use of every skill.

---

## The levels

| Level | Name | Includes | Does not include by default |
|---|---|---|---|
| **0** | Safe base | Working Hermes, profile, rules, glossary, validation and agent inventory. | Extra skills, MCPs, external memory, remote channels. |
| **1** | Everyday | Portable skills for files, documents, PDF, spreadsheets, writing, research and organisation. | Remote services, heavy development tools, specialised media. |
| **2** | Builder | Level 1 + Git/GitHub, code review, planning, debugging, Docker and development flows compatible with the PC. | Tools needing credentials, private repo access or unapproved services. |
| **3** | Creative | Levels 1–2 + image, audio, video, FFmpeg and creative flows whose dependencies were verified. | Large models, local generation or paid services without explicit opt-in. |
| **4** | Advanced selected | Specialised modules chosen one by one: research, automation, MCPs, voice, domotics, blockchain, science, etc. | Anything not specifically ticked and validated. |
| **5** | Curated Full Suite | Every **portable, audited and compatible** module in the kit catalogue that applies to the person's profile. | Archived, personal, project-bound skills; unclear licences; unvalidated dependencies; unapproved accounts/services. |

---

## What "Full Suite" means

**It does not mean blindly copying every skill from the reference machine.**

A Full Suite installs the maximum set that meets all of these criteria:

- it belongs to the portable catalogue shipped with the kit;
- it contains no paths, projects, secrets, personal rules or data from the reference machine;
- it passed the appropriate licence/security review;
- its dependencies were detected or approved for installation;
- it is compatible with the new user's system, disk, hardware and preferences.

Skills in `.archive`, project-specific skills, personal application operations and integrations with private accounts are excluded from Full Suite by default. They may be evaluated separately, never copied automatically.

---

## Catalogue and selection

The kit must provide a catalogue with these columns:

| Field | Meaning |
|---|---|
| Skill name | Exact skill identifier. |
| Category | Documents, development, research, creative, etc. |
| Minimum level | First level at which it can be selected. |
| Portable? | Whether it can travel in the kit without personal data or machine-specific changes. |
| Dependencies | Programs, services, models or accounts required. |
| Action | Install, offer optionally, review or exclude. |

The external AI must show the catalogue relevant to the chosen level and let the person remove skills before installation.

---

## Installation rule

- A Markdown-only skill is still downloaded from the verified source; after review it may be installed as a skill file.
- Skills with binaries, models, services, scripts or dependencies must be downloaded, installed and tested one by one by the external installer.
- A "available" skill is not automatically "installed": availability means it appears in the catalogue and can be selected.
- The final choice is recorded in `DECISIONS.md`; the validated result in `INSTALL_STATE.md`.
