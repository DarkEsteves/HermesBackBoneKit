# Estado da instalação / Installation state

> Actualizar este ficheiro durante a instalação. Não marcar uma fase concluída sem validação real.  
> Update this file during setup. Do not mark a phase complete without real validation.

## Identificação / Identification

- Data de início / Start date:
- Utilizador / User:
- PC / Machine:
- Caminho-base escolhido / Chosen base path:
- Pasta para trabalho temporário da IA / AI temporary-work folder:
- Situação inicial / Starting situation (**uma só / one only**):
  - [ ] Instalação nova / Fresh installation
  - [ ] Migração de Hermes existente / Migration from existing Hermes
  - [ ] **Só tradução PT-PT / PT-PT translation only** (ver `03-Translation-Only/TRANSLATION_ONLY.md`)

> As três opções acima são mutuamente exclusivas. Se escolheres “Só tradução”, ignora o resto deste ficheiro: todas as secções e fases abaixo ficam sem efeito.  
> The three options above are mutually exclusive. If you choose translation-only, ignore the rest of this file: all sections and phases below are void.
- Caminho da instalação antiga, se existir / Old installation path, if any:
- Caminho da cópia de reversão / Rollback copy path:
- Verificação da cópia completa / Complete-copy verification:
- Autorização do utilizador para apagar a cópia antiga / User authorisation to delete old copy: [ ] Ainda não / Not yet  [ ] Sim, registada em `DECISIONS.md` / Yes, recorded in `DECISIONS.md`
- `HERMES_HOME` activo / Active `HERMES_HOME`:
- Configuração activa / Active configuration path:
- Perfil de utilizador Desktop / Desktop user-data path:
- Guard de auto-instalação activo / Self-update guard active: [ ] Não verificado / Not verified  [ ] Validado / Validated
- Excepções aprovadas fora do caminho-base (`AppData`, `ProgramData`, etc.) / Approved exceptions outside the base path (`AppData`, `ProgramData`, etc.):
- Processo/ferramenta de instalação independente / Independent installation process/tool:
- Skills aprovadas individualmente / Individually approved skills:
- Camadas de segurança escolhidas / Security layers chosen: [ ] Nenhuma / None  [ ] RepoScanner  [ ] Quicksand  [ ] Ambas / Both
- Regra de estrelas aprovada / Star rule approved: [ ] Não / No  [ ] Sim, registar em `DECISIONS.md` / Yes, record in `DECISIONS.md`
- Ferramentas descarregadas e verificadas / Tools downloaded and verified: [ ] Não aplicável / N/A  [ ] Em curso / In progress  [ ] Concluído / Done
- Última actualização / Last update:

## Estado por fase / Phase status

| Fase / Phase | Estado / Status | Autorizada? / Authorised? | Resultado verificável / Verifiable result | Bloqueios / Blockers |
|---|---|---|---|---|
| 00 — Preflight | [ ] Não iniciada / Not started | | | |
| R — Só tradução PT-PT / PT-PT translation only | [ ] Não iniciada / Not started | | `locales/pt.desktop.yaml` + idioma `pt` em `config.yaml` + interface em PT após reinício | |
| 01 — Core | [ ] Não iniciada / Not started | | | |
| 02 — Desktop | [ ] Não iniciada / Not started | | | |
| 03 — Skills | [ ] Não iniciada / Not started | | | |
| 04 — MCPs e integrações / MCPs and integrations | [ ] Não iniciada / Not started | | | |
| 05 — Memória / Memory | [ ] Não iniciada / Not started | | | |
| 06 — Canais e automação / Channels and automation | [ ] Não iniciada / Not started | | | |
| 07 — Validação final / Final validation | [ ] Não iniciada / Not started | | | |

## Modo offline / Offline mode

- [ ] Não necessário nesta fase / Not required in this phase
- [ ] Hermes-alvo fechado / Target Hermes closed
- [ ] Gateway/serviços parados e confirmados / Gateway/services stopped and confirmed
- [ ] Backup criado e verificado / Backup created and verified
- Caminho do backup / Backup path:
- Data/hora de paragem / Stop time:
- Data/hora de reinício / Restart time:

## Registo técnico / Technical log

| Data/hora / Date-time | Acção / Action | Ficheiros/componentes / Files/components | Verificação / Verification | Resultado / Result |
|---|---|---|---|---|
| | | | | |

## Próxima acção autorizada / Next authorised action

