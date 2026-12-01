# HermesBackBoneKit

## PT — O que é

Um kit para configurar ou atualizar o Hermes de outra pessoa sem copiar uma instalação pessoal: sem credenciais, tokens, sessões, memórias privadas, `.env`, `auth.json` nem configuração alheia. Funciona por fases, com decisões registadas e validação real antes de cada avanço.

Por enquanto chamamos-lhe **“update ao Hermes”**. O nome vale para a operação de configurar/atualizar uma instalação com esta base; não é o nome de um produto nem uma promessa de tradução oficial.

O kit não instala nada por conta própria. Dá instruções, critérios e modelos para o Agente de IA da pessoa seguir. As skills e as ferramentas de segurança **não vêm empacotadas**: são descarregadas da origem verificada, revistas e instaladas só após aprovação.

## EN — What it is

A kit for setting up or updating someone else's Hermes without copying a personal installation: no credentials, tokens, sessions, private memory, `.env`, `auth.json` or foreign configuration. It works in phases, with recorded decisions and real validation before each step.

For now we call it the **"Hermes update"**. That name describes the operation of setting up or updating an installation with this foundation; it is not a product name and is not a claim of official translation.

The kit installs nothing on its own. It provides instructions, criteria and templates for the person's AI to follow. Skills and security tools **are not packaged inside it**: they are downloaded from a verified source, reviewed and installed only after approval.

---

## PT — Editor de ficheiros (desktop)

`MachineProfileEditor.exe` fica na raiz do kit. É uma janela PyWebView, sem browser, e edita os ficheiros do kit sem copiar dados pessoais.

- **Quatro ficheiros com funções claras:** Perfil da máquina (factos e escolhas), Identidade (questionário para o SOUL), SOUL (identidade final) e Regras de trabalho (procedimentos permanentes).
- **Escolhas explícitas:** cada grupo declara se aceita uma ou várias opções; escolhas únicas desmarcam a anterior e escolhas múltiplas não têm um limite artificial.
- **Editores de texto:** SOUL e Regras abrem num editor estilo Notepad, com numeração de linhas, cores e texto monoespaçado. O texto não é traduzido pelo idioma da app.
- **Protecção contra perda:** o editor obriga a guardar alterações do formulário antes de abrir outro ficheiro e cada gravação cria um `.bak`.
- **Temas e idioma:** tema escuro/claro para a app e para o editor; interface PT/EN. Variáveis: `MPE_LANG`, `MPE_FILE`, `MPE_APP_THEME`, `MPE_ED_THEME`.
- **API local:** `127.0.0.1:4188` com endpoints para saúde, leitura, escolhas, campos e gravação.

### Capturas / Screenshots

![Editor — tema escuro / dark theme](screenshots/main-dark-en.png)

![Editor — tema claro / light theme](screenshots/main-light-en.png)

## EN — File editor (desktop)

`MachineProfileEditor.exe` sits at the kit root. It is a PyWebView window, no browser, and edits kit files without copying personal data.

- **Four files with clear roles:** Machine profile (facts and choices), Identity (SOUL worksheet), SOUL (final identity), and Working rules (lasting procedures).
- **Explicit choices:** each group declares whether it accepts one or several options; single-choice groups clear the previous choice and multi-choice groups have no artificial cap.
- **Text editors:** SOUL and Rules open in a Notepad-style editor with line numbers, colours and monospaced text. File content is not translated by the app language.
- **Data-loss protection:** the editor requires form changes to be saved before another file opens, and every save creates a `.bak`.
- **Themes and language:** dark/light app and editor themes; PT/EN interface. Variables: `MPE_LANG`, `MPE_FILE`, `MPE_APP_THEME`, `MPE_ED_THEME`.
- **Local API:** `127.0.0.1:4188` exposes health, reading, choice, field and save endpoints.

---

## PT — Como usar

1. Abrir `START_HERE.md` e seguir a ordem indicada.
2. Copiar os templates de `00-Preflight/` e preencher apenas o que souber. Nunca escrever segredos nesses ficheiros.
3. Escolher **uma** das entradas:
   - **Escolha rápida — Só tradução PT-PT:** só quer a interface em português. Segue `03-Translation-Only/TRANSLATION_ONLY.md` e ignora tudo o resto. A tradução é provisória, até existir uma oficial na app.
   - **Configuração completa:** escolher a fase inicial e aprovar individualmente as skills pretendidas no perfil. Cada fase precisa de autorização nova.
4. Para alterações grandes, fechar o Hermes-alvo e seguir o modo de instalação externa. O Hermes-alvo não se altera a si próprio.
5. Registar decisões em `DECISIONS.md` e progresso/verificações em `INSTALL_STATE.md`.
6. Só dar uma fase por concluída depois de reiniciar e testar uma capacidade real.

## EN — How to use

1. Open `START_HERE.md` and follow the order given there.
2. Copy the templates from `00-Preflight/` and fill in only what you know. Never write secrets in those files.
3. Choose **one** entry point:
   - **Quick choice — PT-PT translation only:** you only want the Portuguese interface. Follow `03-Translation-Only/TRANSLATION_ONLY.md` and ignore everything else. The translation is temporary, until an official one exists in the app.
   - **Full setup:** choose the initial phase and approve each wanted skill individually in the profile. Each phase needs fresh authorisation.
4. For large changes, close the target Hermes and follow the external installation mode. The target Hermes does not modify itself.
5. Record decisions in `DECISIONS.md` and progress/checks in `INSTALL_STATE.md`.
6. Mark a phase complete only after restarting and testing one real capability.

---

## PT — Mapa

| Pasta / Ficheiro | Para que serve |
|---|---|
| `START_HERE.md` | Ordem de utilização e regra curta. |
| `00-Preflight/` | Perfil da máquina, identidade, modelo de `SOUL.md` e regras de trabalho. |
| `01-Installer/` | Modo externo, fronteira com o Hermes-alvo, migração/reversão, guard de auto-instalação. |
| `02-Skills/` | Níveis 0–5, inventário de referência e catálogo a preencher. |
| `03-Translation-Only/` | Guia rápido da tradução PT-PT e o `pt.desktop.yaml` com 5.700 chaves. |
| `04-Security/` | RepoScanner e Quicksand como camadas opcionais, catálogo de repos e regra das estrelas. |
| `DECISIONS.md` | Decisões humanas, estrelas dadas, módulos adiados. |
| `INSTALL_STATE.md` | Estado técnico, caminhos, backups, bloqueios e verificações. |

## EN — Map

| Folder / File | Purpose |
|---|---|
| `START_HERE.md` | Usage order and short rule. |
| `00-Preflight/` | Machine profile, identity, `SOUL.md` template and working rules. |
| `01-Installer/` | External mode, target-Hermes boundary, migration/rollback, self-update guard. |
| `02-Skills/` | Levels 0–5, reference inventory and catalogue to fill in. |
| `03-Translation-Only/` | PT-PT quick guide and `pt.desktop.yaml` with 5,700 keys. |
| `04-Security/` | RepoScanner and Quicksand as optional layers, repo catalog and star rule. |
| `DECISIONS.md` | Human decisions, stars given, deferred modules. |
| `INSTALL_STATE.md` | Technical state, paths, backups, blockers and checks. |

---

## Regras de trabalho / Working rules

Abre **Regras de trabalho** no editor ou edita [`WORKING_RULES.md`](00-Preflight/WORKING_RULES.md). O separador SOUL continua reservado à identidade e ao estilo da assistente.

Open **Working rules** in the editor or edit [`WORKING_RULES.md`](00-Preflight/WORKING_RULES.md). The SOUL tab remains reserved for the assistant’s identity and style.

---

## PT — Idioma dos ficheiros

Os ficheiros que a pessoa preenche vêm em PT+EN. Todos os outros estão em inglês. `pt.desktop.yaml` é a própria tradução, por isso está em português.

## EN — File languages

Files the person fills in are PT+EN. All other files are in English. `pt.desktop.yaml` is the translation itself, so it is in Portuguese.

---

## Licence / License

HermesBackBoneKit's own source code, templates, documentation and project-owned assets are released under the **Apache License 2.0**. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

`MachineProfileEditor.exe` includes third-party components whose licences remain in force. Their notices are listed in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and reproduced in [`THIRD_PARTY_LICENSES/`](THIRD_PARTY_LICENSES/).

The editor is open source: its buildable source is [`MachineProfileEditor.py`](MachineProfileEditor.py).
