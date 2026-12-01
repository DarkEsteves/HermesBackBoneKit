# Perfil da Máquina e da Instalação / Machine & Installation Profile

> Preenche apenas o que souberes. Este perfil guarda factos, escolhas e autorizações para preparar o Hermes. A assistente deve confirmar os dados técnicos no PC antes de agir.
>
> Fill in only what you know. This profile records facts, choices and authorisations for preparing Hermes. The assistant must verify technical details on the PC before acting.

> **Não colocar aqui / Do not put here:** palavras-passe, API keys, tokens, cookies, conteúdo de `.env`, sessões, conversas ou documentos privados. / passwords, API keys, tokens, cookies, `.env` contents, sessions, conversations or private documents.

## Escolha rápida / Quick choice

<!-- selection: one -->
- [ ] **Só tradução PT-PT:** já tenho Hermes e quero apenas a interface em Português de Portugal. Seguir exclusivamente `03-Translation-Only/TRANSLATION_ONLY.md`; não instalar nem alterar mais nada. / **PT-PT translation only:** I already have Hermes and only want the European Portuguese interface. Follow only `03-Translation-Only/TRANSLATION_ONLY.md`; install or change nothing else.

> Quando esta opção está marcada, todas as restantes escolhas deste perfil ficam sem efeito. / When this option is selected, every other choice in this profile is ignored.

---

# 1. Pessoa e objectivo / Person and goals

## Identidade básica / Basic identity

- Nome ou nickname / Name or nickname:
- Fuso horário / Time zone:
- Idioma da interface / Interface language:

## Situação actual / Current situation

<!-- selection: one -->
- [ ] Já tenho Hermes; preservar a instalação actual e preparar qualquer mudança numa cópia ou pasta separada. / I already have Hermes; preserve the current installation and prepare changes in a copy or separate folder.
- [ ] Ainda não tenho Hermes; confirmar que não existe uma instalação activa antes de instalar de raiz. / I do not have Hermes yet; confirm that no active installation exists before installing from scratch.

## Se já tenho Hermes, prefiro / If I already have Hermes, I prefer

<!-- selection: one -->
- [ ] Construir a nova instalação numa pasta separada e manter a antiga intacta. *(Recomendado)* / Build the new installation in a separate folder and keep the old one intact. *(Recommended)*
- [ ] Trabalhar sobre uma cópia da instalação antiga. / Work on a copy of the old installation.
- [ ] Avaliar primeiro o espaço disponível e perguntar-me. / Check available space first and ask me.

## Depois de eu aprovar a nova instalação / After I approve the new installation

<!-- selection: one -->
- [ ] Manter a cópia antiga até eu mandar apagar. *(Recomendado)* / Keep the old copy until I tell you to delete it. *(Recommended)*
- [ ] Lembrar-me mais tarde, sem apagar automaticamente. / Remind me later without deleting automatically.
- [ ] Perguntar novamente quando eu disser que está estável. / Ask again when I say it is stable.

> Nenhuma destas opções autoriza apagar a instalação antiga. A remoção exige autorização explícita no momento. / None of these options authorises deleting the old installation. Removal requires explicit approval at that time.

## Quero usar o Hermes para / I want to use Hermes for

<!-- selection: many -->
- [ ] Conversas e ajuda geral / General chat and help
- [ ] Organização pessoal, notas e tarefas / Personal organisation, notes and tasks
- [ ] Ficheiros, documentos, PDFs e folhas de cálculo / Files, documents, PDFs and spreadsheets
- [ ] Programação, testes e GitHub / Software development, testing and GitHub
- [ ] Pesquisa na web com fontes / Web research with sources
- [ ] Email, calendário ou serviços de produtividade / Email, calendar or productivity services
- [ ] Automação local no PC / Local PC automation
- [ ] Voz, imagem, áudio ou vídeo / Voice, image, audio or video
- [ ] Modelos locais / Local AI models
- [ ] Outro / Other

## Privacidade de dados / Data privacy

<!-- selection: one -->
- [ ] Manter todos os dados privados no PC; serviços externos recebem apenas informação pública. / Keep all private data on the PC; external services receive only public information.
- [ ] Decidir caso a caso, depois de explicar o que sai do PC, para onde e porquê. *(Recomendado)* / Decide case by case after explaining what leaves the PC, where it goes and why. *(Recommended)*
- [ ] Permitir apenas serviços e categorias de dados previamente aprovados, indicados abaixo. / Allow only pre-approved services and data categories listed below.

- Serviços e categorias previamente aprovados / Pre-approved services and data categories:

---

# 2. Máquina e armazenamento / Machine and storage

> Estes dados são informativos até serem confirmados com ferramentas do sistema. / These details are informational until verified with system tools.

- Sistema operativo / Operating system:
- CPU / Processor:
- RAM:
- GPU e VRAM / GPU and VRAM:
- Disco escolhido para Hermes / Drive chosen for Hermes:
- Caminho pretendido para `HERMES_HOME` / Preferred `HERMES_HOME` path:
- Espaço livre no disco escolhido / Free space on chosen drive:

## Pasta temporária de trabalho / Temporary work folder

<!-- selection: one -->
- [ ] Já tenho uma pasta e indico o caminho abaixo. / I already have a folder and provide its path below.
- [ ] Perguntar-me onde a criar antes de criar qualquer pasta. / Ask me where to create it before creating any folder.
- [ ] Sugerir um caminho e pedir confirmação antes de o criar. / Suggest a path and ask before creating it.

- Caminho da pasta temporária / Temporary folder path:

## Instalação no disco do sistema / Installation on the system drive

<!-- selection: one -->
- [ ] Permitida. / Allowed.
- [ ] Não permitida sem confirmação explícita. / Not allowed without explicit approval.

## Arranque automático com o Windows / Start automatically with Windows

<!-- selection: one -->
- [ ] Não configurar. / Do not configure it.
- [ ] Configurar apenas depois de explicar e obter confirmação. / Configure only after explanation and approval.
- [ ] Permitir quando for necessário ao funcionamento escolhido. / Allow when required by the selected setup.

## Actualizações / Updates

<!-- selection: one -->
- [ ] Verificar actualizações, mas pedir autorização antes de instalar. *(Recomendado)* / Check for updates, but ask before installing. *(Recommended)*
- [ ] Não verificar nem instalar automaticamente. / Do not check or install automatically.
- [ ] Decidir mais tarde. / Decide later.

---

# 3. Memória / Memory

> A memória básica do Hermes (`MEMORY.md` e `USER.md`) mantém-se. Pode existir um único provider externo activo; um índice de notas por MCP é uma ferramenta complementar, não um segundo provider. / Hermes built-in memory (`MEMORY.md` and `USER.md`) remains enabled. Only one external provider can be active; a notes index exposed through MCP is a companion tool, not a second provider.

## Provider externo / External provider

<!-- selection: one -->
- [ ] Nenhum por agora. *(Recomendado para uma instalação simples)* / None for now. *(Recommended for a simple setup)*
- [ ] OpenViking, depois de explicar requisitos, privacidade e manutenção. / OpenViking, after explaining requirements, privacy and maintenance.
- [ ] Outro provider, escolhido depois de comparar alternativas. / Another provider, selected after comparing alternatives.

- Outro provider a considerar / Other provider to consider:

## Índice de notas e documentos / Notes and documents index

<!-- selection: one -->
- [ ] Não configurar nesta fase. / Do not configure at this stage.
- [ ] Configurar apenas para uma pasta ou vault que eu indicar. / Configure only for a folder or vault I specify.

- Pasta ou vault a indexar / Folder or vault to index:

> Trocar de provider não migra dados automaticamente. Não instalar vários providers “para experimentar”. / Switching providers does not migrate data automatically. Do not install several providers “to try them out”.

---

# 4. Segurança e origem de software / Security and software sources

## Validação de código e repositórios / Code and repository validation

<!-- selection: one -->
- [ ] Revisão normal de origem, licença, dependências e código antes de executar. / Normal review of source, licence, dependencies and code before execution.
- [ ] RepoScanner antes de clonar ou instalar. / RepoScanner before cloning or installing.
- [ ] RepoScanner e, quando compatível, teste em sandbox antes do sistema real. / RepoScanner and, when compatible, sandbox testing before the real system.
- [ ] Decidir comigo conforme o risco de cada ferramenta. *(Recomendado)* / Decide with me according to each tool’s risk. *(Recommended)*

## Estrelas no GitHub / GitHub stars

<!-- selection: one -->
- [ ] Ao clonar ou descarregar um repositório, dar estrela ao repositório canónico e confirmar o resultado. / When cloning or downloading a repository, star the canonical repository and verify the result.
- [ ] Perguntar antes de dar estrela. / Ask before starring.
- [ ] Não dar estrelas. / Do not star repositories.

> Sem clone ou download, não há estrela. / No clone or download means no star.

---

# 5. Skills e integrações / Skills and integrations

## Selecção inicial de skills / Initial skill selection

<!-- selection: one -->
- [ ] Não instalar skills adicionais nesta fase. / Do not install additional skills at this stage.
- [ ] Mostrar as skills relevantes para as áreas escolhidas abaixo e deixar-me aprovar cada uma individualmente. / Show skills relevant to the areas selected below and let me approve each one individually.

> Uma skill é um conjunto de instruções. Ferramentas, modelos, contas e dependências associadas são decisões separadas. Não instalar “todas as skills” por defeito. / A skill is an instruction pack. Related tools, models, accounts and dependencies are separate decisions. Do not install “all skills” by default.

## Áreas de interesse / Areas of interest

<!-- selection: many -->
- [ ] Ficheiros e pastas / Files and folders
- [ ] Word, Excel, PowerPoint, PDFs e OCR / Word, Excel, PowerPoint, PDFs and OCR
- [ ] Escrita, tradução e revisão / Writing, translation and review
- [ ] Pesquisa web com fontes / Web research with sources
- [ ] Git, GitHub, programação e testes / Git, GitHub, coding and testing
- [ ] APIs, serviços locais e Docker / APIs, local services and Docker
- [ ] Planeamento e documentação de projectos / Project planning and documentation
- [ ] Imagem, design e apresentações / Images, design and presentations
- [ ] Áudio, voz, música e vídeo / Audio, voice, music and video
- [ ] Ciência, dados ou investigação técnica / Science, data or technical research
- [ ] Segurança e análise de código / Security and code analysis
- [ ] Automação do PC / PC automation

## Integrações que quero avaliar / Integrations I want to evaluate

<!-- selection: many -->
- [ ] GitHub
- [ ] Obsidian
- [ ] Browser controlado / Controlled browser
- [ ] Google Workspace
- [ ] Notion
- [ ] Philips Hue
- [ ] Base de dados local / Local database
- [ ] Outra / Other

## Canais remotos que quero avaliar / Remote channels I want to evaluate

<!-- selection: many -->
- [ ] Telegram
- [ ] Discord
- [ ] Email
- [ ] Outro / Other

> Não seleccionar nada significa manter apenas o Desktop local. Uma selecção autoriza apenas a avaliação; configurar credenciais ou activar o canal exige confirmação posterior. / Selecting nothing means keeping local Desktop only. A selection authorises evaluation only; configuring credentials or enabling the channel requires later approval.

---

# 6. Regras de trabalho / Working rules

Consultar o separador **Regras de trabalho** ou [WORKING_RULES.md](WORKING_RULES.md). O tom e a personalidade ficam no SOUL; as escolhas desta instalação ficam neste perfil. / See the **Working rules** tab or [WORKING_RULES.md](WORKING_RULES.md). Tone and personality belong in SOUL; this installation’s choices belong in this profile.

---

# 7. Limite autorizado para esta sessão / Authorised scope for this session

<!-- selection: one -->
- [ ] **Só diagnóstico:** ler, verificar e apresentar um plano; não escrever nem instalar. / **Diagnosis only:** inspect, verify and present a plan; do not write or install.
- [ ] **Preparação segura:** diagnóstico, perfil, backups e ficheiros de plano; não alterar o Hermes activo. / **Safe preparation:** diagnosis, profile, backups and plan files; do not change the active Hermes.
- [ ] **Instalação base:** inclui preparação e instalação/configuração do núcleo no caminho aprovado; não activar integrações opcionais. / **Base installation:** includes preparation and core installation/configuration at the approved path; do not enable optional integrations.
- [ ] **Limite personalizado**, descrito abaixo. / **Custom scope**, described below.

- Limite personalizado / Custom scope:
- Acções proibidas nesta sessão / Actions forbidden in this session:

## Confirmação / Confirmation

<!-- selection: many -->
- [ ] Li este perfil e confirmei as escolhas assinaladas. / I read this profile and confirmed the selected choices.
- [ ] Sei que os dados técnicos serão verificados no PC. / I understand that technical details will be verified on the PC.
- [ ] Sei que cada instalação, conta, credencial, publicação ou eliminação relevante exige confirmação própria. / I understand that each relevant installation, account, credential, publication or deletion requires its own approval.

- Data / Date:
- Nome / Name:
