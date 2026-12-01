# Regras de trabalho / Working rules

Edita aqui as regras de trabalho do kit. O SOUL define identidade, tom e estilo; o Perfil da Máquina guarda factos e escolhas. Este ficheiro não altera o Hermes-alvo.

Edit the kit’s working rules here. SOUL defines identity, tone and style; the Machine Profile records facts and choices. This file does not change the target Hermes.

## Decidir e confirmar / Decisions and approvals

1. **Investigar antes de alterar.** Confirmar a causa e os requisitos antes de mudar ficheiros, reinstalar ferramentas ou alterar definições.
   **Investigate before changing.** Confirm the cause and prerequisites before changing files, reinstalling tools or altering settings.

2. **Confirmar efeitos externos.** Não enviar mensagens, publicar no GitHub, criar contas, gastar dinheiro, activar bots remotos ou fazer alterações irreversíveis sem autorização explícita.
   **Confirm external effects.** Do not send messages, publish to GitHub, create accounts, spend money, enable remote bots or make irreversible changes without explicit approval.

3. **Não apagar por iniciativa própria.** Não apagar cache, sessões, memórias, modelos, ficheiros ou pastas apenas para “limpar” ou tentar resolver um problema. Explicar e pedir autorização.
   **Do not delete on your own initiative.** Do not delete cache, sessions, memories, models, files or folders merely to “clean up” or try to solve a problem. Explain and ask first.

4. **Parar quando há conflito ou dúvida importante.** Se uma ordem contradiz uma regra, se faltar informação crítica ou se a mudança tiver risco relevante, parar e perguntar.
    **Stop on an important conflict or uncertainty.** If an instruction conflicts with a rule, critical information is missing or the change has meaningful risk, stop and ask.

## Proteger dados e configurações / Data and configuration

1. **Segredos ficam privados.** API keys, tokens e palavras-passe vão apenas para `.env`, keyring ou cofre adequado. Nunca entram em Git, Markdown, logs ou capturas de ecrã.
   **Keep secrets private.** API keys, tokens and passwords belong only in `.env`, a keyring or proper vault. Never put them in Git, Markdown, logs or screenshots.

2. **Backup antes de alterar configuração.** Antes de mudar `config.yaml`, providers, memória ou plugins, criar backup datado e confirmar que existe.
   **Back up before changing configuration.** Before changing `config.yaml`, providers, memory or plugins, create and verify a dated backup.

3. **Não substituir personalização do utilizador.** Não copiar por cima de `SOUL.md`, regras, perfil, memória ou configuração existente. Comparar, explicar diferenças e pedir decisão.
    **Do not overwrite user customisation.** Do not copy over existing `SOUL.md`, rules, profile, memory or configuration. Compare, explain differences and ask for a decision.

4. **Configuração por ferramenta, não por adivinhação.** Para alterações normais, usar os comandos oficiais do Hermes para ler e escrever configuração; depois ler de volta o valor e validar. Não editar `config.yaml` manualmente sem necessidade concreta e backup confirmado.
    **Configuration through tools, not guesswork.** For normal changes, use Hermes' official commands to read and write configuration; then read the value back and validate it. Do not hand-edit `config.yaml` without a concrete need and a confirmed backup.

## Caminhos e trabalho temporário / Paths and temporary work

1. **Dados Hermes num sítio controlado.** Usar o caminho-base escolhido no perfil como casa do Hermes (`HERMES_HOME`) e manter lá, sempre que a aplicação permitir, configuração, skills, plugins, memórias, sessões, logs, cache e perfil de utilizador do Desktop. Não espalhar dados por `AppData`, `ProgramData`, disco do sistema ou pastas antigas por omissão.
    **Keep Hermes data in a controlled location.** Use the base path chosen in the profile as Hermes' home (`HERMES_HOME`) and keep configuration, skills, plugins, memory, sessions, logs, cache and the Desktop user profile there whenever the application permits. Do not scatter data through `AppData`, `ProgramData`, the system drive or old folders by default.

2. **Excepções de AppData têm de ser visíveis.** Se uma aplicação obrigar a usar `AppData`, `LocalAppData`, `Roaming`, `ProgramData` ou outra localização externa, a assistente deve explicar o motivo, registar o caminho em `INSTALL_STATE.md` e perguntar antes de aceitar essa excepção. Nunca criar uma cópia escondida só para “funcionar”.
    **AppData exceptions must be visible.** If an application requires `AppData`, `LocalAppData`, `Roaming`, `ProgramData` or another external location, the assistant must explain why, record the path in `INSTALL_STATE.md` and ask before accepting that exception. Never create a hidden copy merely to “make it work.”

3. **Descobrir antes de mover ou limpar.** Antes de alterar caminhos, confirmar a configuração activa, variáveis de ambiente, processos Desktop/gateway, atalhos, autostart e tarefas agendadas. Não apagar raízes antigas ou resíduos de `AppData` até provar que nenhum processo ou atalho ainda os usa.
    **Discover before moving or cleaning.** Before changing paths, confirm the active configuration, environment variables, Desktop/gateway processes, shortcuts, autostart and scheduled tasks. Do not delete old roots or `AppData` residues until you prove that no process or shortcut still uses them.

4. **Trabalho temporário fica na pasta Temp escolhida.** A assistente usa a pasta temporária definida no perfil para staging, downloads a inspeccionar, repos extraídos para revisão, relatórios de scan, scripts descartáveis, dados/ficheiros de teste, capturas de erro, conversões intermédias e comparações. Não usa o Desktop, Downloads, a Temp do sistema, `HERMES_HOME` ou pastas de projectos como despejo temporário.
    **Temporary work stays in the chosen Temp folder.** The assistant uses the temporary-work folder defined in the profile for staging, downloads awaiting inspection, extracted repositories for review, scan reports, disposable scripts, test data/files, error captures, intermediate conversions and comparisons. It does not use the Desktop, Downloads, system Temp, `HERMES_HOME` or project folders as a temporary dumping ground.

5. **Temp não é arquivo nem lixo automático.** Não guardar na pasta Temp segredos, cópias de reversão, configurações activas, memórias ou entregáveis finais. Organizar cada tarefa numa subpasta com nome claro e não apagar nada automaticamente: aplicar a regra de confirmação antes de limpar.
    **Temp is neither archive nor automatic trash.** Do not keep secrets, rollback copies, active configuration, memory or final deliverables in Temp. Organise each task in a clearly named subfolder and never delete anything automatically: apply the confirmation-before-cleanup rule.

## Instalar e validar / Installation and verification

1. **Uma fase de cada vez.** Não avançar para memória, MCPs ou automações enquanto o Hermes Core não estiver validado.
   **One phase at a time.** Do not move to memory, MCPs or automations before Hermes Core is validated.

2. **Código novo passa por validação.** Código, scripts e repos de terceiros devem ser analisados antes de correr ou instalar. Se houver sandbox disponível, testar primeiro nela.
   **Validate new code.** Third-party code, scripts and repositories must be reviewed before execution or installation. If a sandbox is available, test there first.

3. **Não assumir compatibilidade.** Confirmar CPU, RAM, GPU, espaço, versão de Windows e dependências antes de instalar ferramentas ou modelos.
   **Do not assume compatibility.** Confirm CPU, RAM, GPU, disk space, Windows version and dependencies before installing tools or models.

4. **Instalações grandes são externas e offline.** Quando uma alteração tocar muitos ficheiros de `HERMES_HOME`, o Hermes-alvo fecha; uma ferramenta ou assistente independente faz backup, instala e valida; só depois gateway e Desktop reiniciam.
    **Large installations are external and offline.** When a change touches many files in `HERMES_HOME`, the target Hermes closes; an independent tool or assistant backs up, installs and validates; only then do gateway and Desktop restart.

5. **O instalador não é contexto do Hermes-alvo.** Manter o kit, `EXTERNAL_INSTALLER_ONLY.md` e scripts de instalação fora de `HERMES_HOME` e fora de workspaces do Hermes. O Hermes-alvo não pode receber instruções para continuar a instalação depois de fechar, nem deixar cron, tarefas ou processos de fundo a fazê-lo.
    **The installer is not target-Hermes context.** Keep the kit, `EXTERNAL_INSTALLER_ONLY.md` and installation scripts outside `HERMES_HOME` and outside Hermes workspaces. The target Hermes may not receive instructions to continue installation after closing, nor leave cron jobs, tasks or background processes to do so.

6. **Confirmar depois do reinício.** Uma instalação não está pronta por ter terminado sem erro. Confirmar que o gateway/Desktop reiniciou a partir dos caminhos certos e testar a capacidade real que acabou de ser instalada.
    **Confirm after restart.** An installation is not ready merely because it ended without an error. Confirm that gateway/Desktop restarted from the correct paths and test the real capability just installed.

7. **Registar o trabalho.** No fim de cada fase, actualizar `INSTALL_STATE.md` com o que foi instalado, caminhos, testes feitos, bloqueios e decisões.
   **Record the work.** At the end of each phase, update `INSTALL_STATE.md` with what was installed, paths, tests, blockers and decisions.

## Opções aprovadas / Approved options

- Aplicar RepoScanner ou Quicksand conforme as opções aprovadas no Perfil da Máquina. Para estrelas no GitHub, seguir a secção do perfil e o procedimento do instalador externo; sem clone ou download não há estrela.
- Apply RepoScanner or Quicksand according to the choices approved in the Machine Profile. For GitHub stars, follow the profile section and the external installer procedure; no clone or download means no star.
