# HermesBackBoneKit

## PT — O que é

Um kit para configurar ou atualizar o Hermes de outra pessoa sem copiar uma instalação pessoal: sem credenciais, tokens, sessões, memórias privadas, `.env`, `auth.json` nem configuração alheia. Funciona por fases, com decisões registadas e validação real antes de cada avanço.

Por enquanto chamamos-lhe **“update ao Hermes”**. O nome vale para a operação de configurar/atualizar uma instalação com esta base; não é o nome de um produto nem uma promessa de tradução oficial.

O kit não instala nada por conta própria. Dá instruções, critérios e modelos para a IA da pessoa seguir. As skills e as ferramentas de segurança **não vêm empacotadas**: são descarregadas da origem verificada, revistas e instaladas só após aprovação.

## EN — What it is

A kit for setting up or updating someone else's Hermes without copying a personal installation: no credentials, tokens, sessions, private memory, `.env`, `auth.json` or foreign configuration. It works in phases, with recorded decisions and real validation before each step.

For now we call it the **"Hermes update"**. That name describes the operation of setting up or updating an installation with this foundation; it is not a product name and is not a claim of official translation.

The kit installs nothing on its own. It provides instructions, criteria and templates for the person's AI to follow. Skills and security tools **are not packaged inside it**: they are downloaded from a verified source, reviewed and installed only after approval.

---

## PT — Como usar

1. Abrir `START_HERE.md` e seguir a ordem indicada.
2. Copiar os templates de `00-Preflight/` e preencher apenas o que souber. Nunca escrever segredos nesses ficheiros.
3. Escolher **uma** das entradas:
   - **Escolha rápida — Só tradução PT-PT:** só quer a interface em português. Segue `03-Translation-Only/TRANSLATION_ONLY.md` e ignora tudo o resto. A tradução é provisória, até existir uma oficial na app.
   - **Configuração completa:** escolher a fase inicial e o nível de skills no perfil. Cada fase precisa de autorização nova.
4. Para alterações grandes ou Full Suite, usar um **agente externo** com o Hermes-alvo desligado. O Hermes-alvo não se altera a si próprio; o plugin `hermes-self-update-guard` bloqueia pedidos de auto-instalação e devolve o aviso para usar outro agente.
5. Registar decisões em `DECISIONS.md` e progresso/verificações em `INSTALL_STATE.md`.
6. Só dar uma fase por concluída depois de reiniciar e testar uma capacidade real.

## EN — How to use

1. Open `START_HERE.md` and follow the order given there.
2. Copy the templates from `00-Preflight/` and fill in only what you know. Never write secrets in those files.
3. Choose **one** entry point:
   - **Quick choice — PT-PT translation only:** you only want the Portuguese interface. Follow `03-Translation-Only/TRANSLATION_ONLY.md` and ignore everything else. The translation is temporary, until an official one exists in the app.
   - **Full setup:** choose the initial phase and the skill level in the profile. Each phase needs fresh authorisation.
4. For large changes or a Full Suite, use an **external agent** with the target Hermes switched off. The target Hermes does not modify itself; the `hermes-self-update-guard` plugin blocks self-installation requests and returns a notice to use another agent.
5. Record decisions in `DECISIONS.md` and progress/checks in `INSTALL_STATE.md`.
6. Mark a phase complete only after restarting and testing one real capability.

---

## PT — Mapa

| Pasta / Ficheiro | Para que serve |
|---|---|
| `START_HERE.md` | Ordem de utilização e regra curta. |
| `00-Preflight/` | Perfil, inventário de agentes, identidade da IA, modelo de `SOUL.md`. |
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
| `00-Preflight/` | Profile, agent inventory, AI identity, `SOUL.md` template. |
| `01-Installer/` | External mode, target-Hermes boundary, migration/rollback, self-update guard. |
| `02-Skills/` | Levels 0–5, reference inventory and catalogue to fill in. |
| `03-Translation-Only/` | PT-PT quick guide and `pt.desktop.yaml` with 5,700 keys. |
| `04-Security/` | RepoScanner and Quicksand as optional layers, repo catalog and star rule. |
| `DECISIONS.md` | Human decisions, stars given, deferred modules. |
| `INSTALL_STATE.md` | Technical state, paths, backups, blockers and checks. |

---

## PT — Regras que não mudam

- O Hermes-alvo não se instala nem se atualiza a si próprio enquanto está a correr.
- Nenhum dado pessoal, segredo ou configuração privada da máquina de referência entra no kit.
- Full Suite quer dizer a Full Suite **curada**, não todas as skills existentes.
- Uma camada de segurança por decisão: RepoScanner e Quicksand são opcionais e nunca trazem repos empacotados.
- Ao clonar ou descarregar um repo, dar estrela ao repo canónico e confirmar com HTTP 204; sem clone, sem estrela; estrela nunca se retira.
- Nada se apaga sem autorização explícita; a cópia antiga só sai depois de dois portões: validação técnica e teste do utilizador.

## EN — Rules that do not change

- The target Hermes does not install or update itself while running.
- No personal data, secret or private configuration from the reference machine enters the kit.
- Full Suite means the **curated** suite, not every existing skill.
- Security layers are a decision: RepoScanner and Quicksand are optional and ship no packaged repos.
- When cloning or downloading a repo, star the canonical repo and confirm with HTTP 204; no clone, no star; a star is never removed.
- Nothing is deleted without explicit authorisation; the old copy is removed only after two gates: technical validation and user testing.

---

## PT — Idioma dos ficheiros

Os ficheiros que a pessoa preenche vêm em PT+EN. Todos os outros estão em inglês. `pt.desktop.yaml` é a própria tradução, por isso está em português.

## EN — File languages

Files the person fills in are PT+EN. All other files are in English. `pt.desktop.yaml` is the translation itself, so it is in Portuguese.
