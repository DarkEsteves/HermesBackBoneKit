# Perfil da Máquina e do Utilizador / Machine & User Profile

> **Para que serve / What this is for**  
> Preenche este ficheiro antes de um Agente de IA configurar o Hermes. Ele dá ao Agente de IA os factos necessários para escolher uma instalação compatível, segura e fácil de manter.  
> Fill this in before asking an AI agent to configure Hermes. It gives the AI agent the facts it needs to choose a compatible, safe and maintainable setup.
>
> **Não colocar aqui / Do not put here**  
> Não escrevas palavras-passe, API keys, tokens, cookies, ficheiros `.env` reais, conversas, bases de dados, sessões nem documentos privados.  
> Do not put passwords, API keys, tokens, cookies, real `.env` files, conversations, databases, sessions or private documents here.
>
> **Como usar / How to use**  
> Assinala as opções e responde apenas ao que souberes. O Agente de IA deve confirmar os dados técnicos no próprio PC; este ficheiro é uma intenção e uma base de decisão, não substitui verificações reais.  
> Tick the options and answer only what you know. The AI agent must verify technical details on the actual PC; this file is intent and decision context, not a replacement for live checks.
>
> **Regra de prioridade / Priority rule**  
> Se assinalares **“Opção rápida — Só tradução PT-PT”** na **Escolha rápida no topo**, **todas as outras opções deste ficheiro ficam sem efeito**. O Agente de IA ignora todas as secções, não faz perguntas, não preenche inventários e não instala nada além da tradução. O único guia é `03-Translation-Only/TRANSLATION_ONLY.md`. A própria opção assinalada é a autorização; não é preciso assinar a declaração final.  
> If you tick **“Quick option — PT-PT translation only”** in the **Quick choice at the top**, **every other option in this file is void**. The AI agent ignores all sections, asks nothing, fills in no inventories and installs nothing beyond the translation. The only guide is `03-Translation-Only/TRANSLATION_ONLY.md`. The ticked option itself is the authorisation; the final declaration does not need signing.

> **Opções mutuamente exclusivas / Mutually exclusive options:** em cada grupo de opções, assinalar **no máximo uma**. Se assinalares “Nenhuma”, as restantes do mesmo grupo ficam sem efeito. Em caso de conflito, a regra da tradução acima prevalece sobre todas.  
> **Mutually exclusive options:** tick **at most one** option in each group. If you tick “None”, the other options in that group are void. In case of conflict, the translation rule above prevails over everything.

## Escolha rápida / Quick choice

- [ ] **Opção rápida — Só tradução PT-PT:** já tenho Hermes e quero apenas a interface em Português de Portugal. Seguir `03-Translation-Only/TRANSLATION_ONLY.md`. Não instala skills, MCPs, plugins, memória extra nem guard; não altera mais nada. 
  **Quick option — PT-PT translation only:** I already have Hermes and only want the European Portuguese interface. Follow `03-Translation-Only/TRANSLATION_ONLY.md`. It installs no skills, MCPs, plugins, extra memory or guard; it changes nothing else.

> **Esta opção é exclusiva / This option is exclusive:** quando assinalada, ignora todas as outras opções do perfil, todas as fases 00–07, todos os níveis de skills e todos os fluxos de instalação externa. Não é preciso preencher mais nada nem assinar a declaração final. 
> **This option is exclusive:** when ticked, ignore every other option in the profile, all phases 00–07, all skill levels and all external-install flows. Nothing else needs filling in and the final declaration does not need signing.

---

## Glossário rápido / Quick glossary

| Termo | Explicação simples / Plain explanation |
|---|---|
| **Hermes** | O programa/agente principal: conversa, usa ferramentas e pode trabalhar no PC, em ficheiros ou em serviços autorizados. / The main agent application: it chats, uses tools and can work with the PC, files or authorised services. |
| **Modelo de IA / AI model** | O “cérebro” que gera respostas. Pode ser online, através de um provider, ou local, a correr no próprio PC. / The model that generates answers. It can run online through a provider or locally on the PC. |
| **Provider** | O serviço que fornece modelos de IA, por exemplo OpenAI, Anthropic, Google, OpenRouter ou um servidor local. / The service that provides AI models, such as OpenAI, Anthropic, Google, OpenRouter or a local server. |
| **Ollama** | Programa que permite descarregar e correr alguns modelos de IA localmente. Dá mais privacidade e controlo, mas usa RAM, disco e, por vezes, GPU. Não é necessário para usar Hermes com modelos online. / A program for downloading and running some AI models locally. It gives more privacy and control, but uses RAM, disk and sometimes GPU. It is not required when using Hermes with online models. |
| **Skill** | Um manual especializado que ensina ao Hermes como tratar de uma tarefa: GitHub, PDFs, Docker, investigação, folhas de cálculo, etc. Uma skill não é necessariamente um programa instalado. / A specialised instruction pack that teaches Hermes how to handle a task: GitHub, PDFs, Docker, research, spreadsheets, and so on. A skill is not necessarily an installed program. |
| **MCP** | “Model Context Protocol”. É uma ligação entre o Hermes e outra ferramenta ou serviço. Por exemplo, um MCP pode dar acesso controlado ao Obsidian, GitHub, uma base de dados ou luzes Hue. / A controlled connection between Hermes and another tool or service. An MCP can expose Obsidian, GitHub, a database or Hue lights to Hermes. |
| **Plugin** | Extensão que acrescenta uma capacidade ao Hermes. Pode fornecer ferramentas, um provider de memória, uma integração ou comportamento adicional. / An extension that adds a capability to Hermes. It can provide tools, a memory provider, an integration or extra behaviour. |
| **Perfil Hermes / Hermes profile** | Uma identidade separada do Hermes, com configuração, memórias, sessões, skills e estado próprios. Serve quando a mesma pessoa quer assistentes Hermes com funções realmente diferentes. / A separate Hermes identity with its own configuration, memories, sessions, skills and state. Use it when the same person needs Hermes assistants with genuinely different roles. |
| **Agente externo / External agent** | Outro assistente ou ferramenta de IA instalada no PC, por exemplo um agente de programação, um editor com IA ou um CLI. Não passa automaticamente a ser um agente Hermes. / Another AI assistant or tool installed on the PC, such as a coding agent, AI editor or CLI. It does not automatically become a Hermes agent. |
| **Registo de agentes / Agent inventory** | Um ficheiro que diz ao Hermes que outros agentes existem, para que servem, como são lançados e quais são os seus limites. / A file that tells Hermes which other agents exist, what they are for, how they are launched and what their limits are. |
| **Memória / Memory** | Informação que o Hermes pode usar entre conversas: preferências, regras, projectos ou factos relevantes. Não é o mesmo que o histórico completo dos chats. / Information Hermes can use across conversations: preferences, rules, projects or relevant facts. It is not the same as full chat history. |
| **Gateway** | O processo que liga o Hermes ao Desktop, Telegram, Discord ou outros canais. / The process that connects Hermes to Desktop, Telegram, Discord or other channels. |
| **Cron / automação agendada** | Uma tarefa que corre em horários definidos, por exemplo um resumo diário. Não deve ser activada sem o utilizador perceber o que faz e onde envia resultados. / A task that runs on a schedule, for example a daily briefing. It must not be enabled until the user understands what it does and where results are sent. |
| **`.env`** | Ficheiro privado para segredos, como API keys e tokens. Nunca deve ser publicado no GitHub nem enviado a outra pessoa. / Private file for secrets such as API keys and tokens. It must never be published to GitHub or shared. |
| **`config.yaml`** | Ficheiro de definições do Hermes: idioma, provider, ferramentas, paths e comportamento. Não deve levar segredos. / Hermes settings file: language, provider, tools, paths and behaviour. It must not contain secrets. |

### Glossário das memórias / Memory glossary

| Sistema / System | O que é e o que faz / What it is and what it does | Como funciona, em linguagem simples / How it works, in plain language |
|---|---|---|
| **Memória básica do Hermes / Built-in Hermes memory** | A memória local simples do Hermes, guardada em `MEMORY.md` e `USER.md`. Serve para regras, preferências e factos que devem acompanhar o utilizador. / Hermes' simple local memory, stored in `MEMORY.md` and `USER.md`. It holds rules, preferences and facts that should follow the user. | O Agente de IA guarda e consulta notas de texto curadas. É transparente: o utilizador pode ler, corrigir e fazer backup dos ficheiros. Não tenta guardar cada frase de cada conversa. / The AI agent saves and reads curated text notes. It is transparent: the user can read, correct and back up the files. It does not try to save every sentence from every chat. |
| **Histórico de sessões / Session history** | As conversas e resultados de sessões anteriores. Ajuda a reencontrar o que foi dito, mas não é uma memória organizada de longo prazo. / Previous conversations and session results. It helps find what was said, but is not organised long-term memory. | O Hermes guarda transcrições e índices de pesquisa. Só recupera algo quando há uma pesquisa ou uma ferramenta que o consulte. / Hermes stores transcripts and search indexes. It retrieves something only when a search or tool queries it. |
| **Provider externo de memória / External memory provider** | Um sistema adicional que melhora a recordação entre sessões, por exemplo com factos, pesquisa por significado ou relações entre informações. / An additional system that improves recall across sessions, for example through facts, semantic search or relationships between information. | O Hermes envia-lhe factos/contexto e o provider devolve informação relevante quando é preciso. **Só um provider externo pode ficar activo de cada vez.** / Hermes sends it facts/context and the provider returns relevant information when needed. **Only one external provider can be active at a time.** |
| **OpenViking** | O provider externo que usamos como referência. Serve para guardar conhecimento estruturado e encontrá-lo por significado. / The external provider used as the reference setup. It stores structured knowledge and finds it by meaning. | Corre como serviço local e cria representações semânticas, chamadas embeddings, para relacionar perguntas com informação parecida, mesmo quando as palavras não são exactamente iguais. / It runs as a local service and creates semantic representations, called embeddings, to relate questions to similar information even when the wording differs. |
| **MemPalace** | Um índice de notas e documentos exposto ao Hermes como MCP. Não é o provider de memória principal. / A notes and documents index exposed to Hermes as an MCP. It is not the main memory provider. | Lê uma pasta, por exemplo um vault Obsidian, cria um índice pesquisável e devolve trechos relevantes. As notas originais continuam a ser a fonte de verdade; o índice é uma cópia derivada e precisa de ser actualizado quando elas mudam. / It reads a folder, for example an Obsidian vault, creates a searchable index and returns relevant passages. The original notes remain the source of truth; the index is derived and must be refreshed when they change. |
| **Holographic** | Provider local alternativo baseado numa base de factos SQLite. / Alternative local provider based on a SQLite fact store. | Guarda factos localmente, pesquisa-os por texto e pode usar pesquisa semântica opcional. É mais simples do que um serviço de conhecimento completo. / It stores facts locally, searches them by text and can use optional semantic search. It is simpler than a full knowledge service. |
| **ByteRover** | Provider local-first pensado para conhecimento técnico e de desenvolvimento. / Local-first provider aimed at technical and development knowledge. | Organiza conhecimento de forma hierárquica através da sua própria ferramenta/CLI. / It organises knowledge hierarchically through its own tool/CLI. |
| **RetainDB** | Provider de memória híbrido gerido. / Managed hybrid memory provider. | Combina armazenamento e recuperação através de um serviço externo ou modo local, consoante a configuração. Pode exigir conta e API key. / It combines storage and retrieval through an external service or local mode, depending on configuration. It may require an account and API key. |
| **Mem0** | Provider focado em extrair e consolidar factos automaticamente. / Provider focused on automatically extracting and consolidating facts. | Analisa interacções, tenta guardar apenas factos úteis e evita duplicados. Pode usar cloud ou uma instalação própria, conforme o modo. / It analyses interactions, tries to save only useful facts and avoids duplicates. It can use cloud or a self-hosted setup, depending on the mode. |
| **Hindsight** | Provider orientado para relações entre entidades e grafo de conhecimento. / Provider focused on relationships between entities and a knowledge graph. | Liga pessoas, projectos, decisões e factos para recuperar contexto através dessas relações. / It links people, projects, decisions and facts so context can be retrieved through those relationships. |
| **Supermemory** | Provider de memória semântica orientado para perfil e continuidade. / Semantic memory provider focused on profile and continuity. | Guarda informação de perfil/sessões e tenta trazer de volta o contexto relacionado em novas conversas. / It stores profile/session information and tries to bring related context back in new chats. |
| **Honcho** | Provider focado em modelar utilizador e agente ao longo de várias sessões ou perfis. / Provider focused on modelling the user and agent across several sessions or profiles. | Mantém informação sobre preferências, contexto e relações entre agentes, quando essa camada faz sentido. / It retains information about preferences, context and relationships between agents when that layer is useful. |

---

# 1. Pessoa e objectivo / Person and goals

## Identidade e idioma / Identity and language

- Nome ou nickname / Name or nickname:
- Nome visível do Agente de IA / AI agent display name:
- Como o nome é pronunciado, se for relevante / How the name is pronounced, if relevant:
- A personalidade parte de / Personality starts from:
  - [ ] Base do Agente de IA: calorosa, directa, curiosa e ponderada; pode discordar com honestidade. / AI agent base: warm, direct, curious and thoughtful; may disagree honestly.
  - [ ] Uma base neutra e profissional. / A neutral, professional base.
  - [ ] Uma definição totalmente minha. / A fully custom definition.
  - [ ] Já tenho um `SOUL.md`; o Agente de IA deve lê-lo, resumir diferenças e nunca o substituir sem a minha autorização. / I already have a `SOUL.md`; the AI agent must read it, summarise differences and never replace it without my permission.
- Ficheiro de decisões do Agente de IA / AI agent identity decisions file:
  - [ ] Vou preencher `00-Preflight/AI_IDENTITY.template.md`. / I will fill in `00-Preflight/AI_IDENTITY.template.md`.
  - [ ] Quero que o Agente de IA faça perguntas simples e o preencha comigo. / I want the AI agent to ask simple questions and fill it in with me.

- Fuso horário / Time zone:
  - [ ] Não sei — o Agente de IA deve detectá-lo automaticamente no Windows e mostrar-me o resultado antes de o guardar. / I do not know — the AI agent should detect it automatically in Windows and show me the result before saving it.
  - [ ] Já sei qual é:
- Nível técnico / Technical confidence:
  - [ ] Quero explicações simples e confirmação antes de mudanças importantes. / I want simple explanations and confirmation before important changes.
  - [ ] Consigo seguir passos técnicos, mas não quero gerir tudo manualmente. / I can follow technical steps, but do not want to manage everything manually.
  - [ ] Avançado: aceito configuração técnica e diagnóstico detalhado. / Advanced: I am comfortable with technical setup and detailed troubleshooting.

## Situação inicial do Hermes / Initial Hermes situation

> **Escolher UMA / Pick ONE.** As opções são mutuamente exclusivas: não assinalar “Já tenho” e “Ainda não tenho” ao mesmo tempo. Se escolheres a tradução na Escolha rápida no topo, deixa esta secção em branco. 
> **Pick ONE.** These options are mutually exclusive: do not tick both. If you choose translation-only in the Quick choice at the top, leave this section blank.

- [ ] **Já tenho Hermes e quero aplicar esta base ao que já uso.** O Agente de IA externo deve criar e verificar uma cópia completa da instalação antiga antes de construir/testar a nova. A instalação antiga só pode ser apagada depois de eu testar a nova e autorizar explicitamente. Antes de mudar qualquer configuração que já exista, deve comparar, mostrar a diferença e pedir a minha decisão. 
  **I already have Hermes and want to apply this foundation to what I use.** The external AI must create and verify a complete copy of the old installation before building/testing the new one. The old installation may only be deleted after I test the new one and explicitly authorise it. Before changing any existing configuration, it must compare, show the difference and ask for my decision.
- [ ] **Ainda não tenho Hermes e quero instalar de raiz com esta base.** O Agente de IA deve confirmar primeiro que não existe uma instalação activa antiga escondida. 
  **I do not have Hermes yet and want a fresh installation with this foundation.** The AI agent must first confirm that no hidden old active installation exists.

> Ver procedimento completo em `01-Installer/MIGRATION_AND_ROLLBACK.md`.  
> See the complete procedure in `01-Installer/MIGRATION_AND_ROLLBACK.md`.

### Preferências de migração / Migration preferences

> **Só preencher se “Já tenho Hermes” estiver assinalado acima.** Se for instalação nova ou só tradução, ignorar esta secção inteira e deixar em branco. Dentro de cada sub-grupo, escolher **uma** opção.  
> **Only fill this in if “I already have Hermes” is ticked above.** For a fresh installation or translation-only, ignore this whole section and leave it blank. Within each sub-group, choose **one** option.

- Se já tenho Hermes, prefiro / If I already have Hermes, I prefer **uma / one**:
  - [ ] Construir o Hermes novo numa pasta separada e manter o antigo intacto. *(Recomendado)* / Build the new Hermes in a separate folder and keep the old one intact. *(Recommended)*
  - [ ] Trabalhar sobre uma cópia do Hermes antigo, mantendo o original preservado. / Work on a copy of the old Hermes while preserving the original.
  - [ ] O Agente de IA avalia primeiro o espaço em disco e pergunta-me qual é melhor. / The AI agent first evaluates disk space and asks me which is best.
- Depois de eu aprovar o Hermes novo / After I approve the new Hermes, **uma / one**:
  - [ ] Manter a cópia antiga até eu mandar apagar. *(Recomendado)* / Keep the old copy until I tell it to delete it. *(Recommended)*
  - [ ] Lembrar-me daqui a ____ dias, sem apagar automaticamente. / Remind me after ____ days, without deleting automatically.
  - [ ] Perguntar-me novamente quando eu disser que está estável. / Ask me again when I say it is stable.

> “Lembrar-me daqui a X dias” é apenas um lembrete, **nunca** autorização para apagar. Só o checkbox **“Autorizo apagar a cópia/instalação antiga”** em `01-Installer/MIGRATION_AND_ROLLBACK.md` autoriza a remoção, registando a decisão em `DECISIONS.md`.  
> “Remind me in X days” is only a reminder, **never** authorisation to delete. Only the **“I authorise deleting the old copy/installation”** checkbox in `01-Installer/MIGRATION_AND_ROLLBACK.md` authorises removal, with the decision recorded in `DECISIONS.md`.

## Para que quero usar Hermes / What I want Hermes for

Assinala o que interessa agora. O resto pode ser acrescentado mais tarde.  
Tick what matters now. The rest can be added later.

- [ ] Conversas e ajuda geral / General chat and help
- [ ] Organização pessoal e tarefas / Personal organisation and tasks
- [ ] Ficheiros, documentos, PDFs e folhas de cálculo / Files, documents, PDFs and spreadsheets
- [ ] Programação / Software development
- [ ] GitHub, issues e pull requests / GitHub, issues and pull requests
- [ ] Pesquisa na web / Web research
- [ ] Notas Obsidian / Obsidian notes
- [ ] Email, calendário ou Google Workspace / Email, calendar or Google Workspace
- [ ] Automação local no PC / Local PC automation
- [ ] Telegram, Discord ou outro canal remoto / Telegram, Discord or another remote channel
- [ ] Voz: texto-para-fala ou fala-para-texto / Voice: text-to-speech or speech-to-text
- [ ] Modelos locais / Local AI models
- [ ] Outro / Other:

## Privacidade de dados / Data privacy

- [ ] Perguntar sempre antes de enviar ficheiros, texto privado ou dados pessoais para um serviço externo. *(Recomendado)*  
  Always ask before sending files, private text or personal data to an external service. *(Recommended)*
- [ ] Permitir serviços externos apenas para pesquisa pública; dados privados ficam no PC até eu decidir.  
  Allow external services only for public research; private data stays on the PC until I decide.
- [ ] Quando algo sair do PC, explicar claramente o que sai, para onde e porquê.  
  When something leaves the PC, clearly explain what leaves, where it goes and why.

---

# 2. Máquina e armazenamento / Machine and storage

> O Agente de IA deve confirmar estes dados com ferramentas do sistema antes de instalar software.  
> The AI agent must confirm these details with system tools before installing software.

| Campo / Field | Resposta / Answer |
|---|---|
| Sistema operativo / Operating system | |
| CPU / Processor | |
| RAM | |
| GPU e VRAM / GPU and VRAM | |
| Disco do sistema / System drive | |
| Disco escolhido para Hermes / Drive chosen for Hermes | |
| Caminho pretendido / Preferred Hermes path | |
| Espaço livre no disco escolhido / Free space on chosen drive | |
| Tem SSD? / Is it an SSD? | |
| Tem portátil? / Is this a laptop? | |
| Ligação à internet estável? / Stable internet connection? | |

## Pasta temporária do Agente de IA / AI agent temporary-work folder

> Esta pasta é para staging, testes, relatórios e outros ficheiros provisórios. Fica fora de `HERMES_HOME` e não deve ser a Temp do sistema, Desktop, Downloads ou uma pasta de projecto.  
> This folder is for staging, tests, reports and other temporary files. It stays outside `HERMES_HOME` and must not be system Temp, Desktop, Downloads or a project folder.

- [ ] **Já tenho uma pasta:**
  - Caminho / Path:
- [ ] **Perguntar-me onde a criar antes de criar qualquer pasta.** / Ask me where to create it before creating any folder.
- [ ] **Usar a sugestão do Agente de IA, mas mostrar o caminho e pedir confirmação antes de criar.** / Use the AI agent's suggestion, but show the path and ask for confirmation before creating it.

> Se nada estiver assinalado, o Agente de IA **tem de perguntar**; não cria uma pasta Temp por iniciativa própria.  
> If nothing is ticked, the AI agent **must ask**; it does not create a Temp folder on its own initiative.

## Limites e preferências de instalação / Installation limits and preferences

- Posso instalar no disco do sistema (`C:`)? / May software be installed on the system drive (`C:`)?
  - [ ] Sim / Yes
  - [ ] Não, perguntar primeiro / No, ask first
- Posso instalar serviços que arrancam com o Windows? / May services start automatically with Windows?
  - [ ] Não / No
  - [ ] Só com confirmação explícita / Only with explicit approval
  - [ ] Sim, se forem explicados e necessários / Yes, if explained and needed

## Actualizações / Updates

- [ ] Não actualizar Hermes, skills ou plugins automaticamente; avisar primeiro. *(Recomendado)*  
  Do not update Hermes, skills or plugins automatically; notify me first. *(Recommended)*
- [ ] O Agente de IA pode verificar actualizações, mas pede autorização antes de instalar qualquer uma.  
  The AI agent may check for updates, but asks for permission before installing any of them.
- [ ] Decidir mais tarde. / Decide later.

---

# 3. Memória: escolha explicada / Memory: explained choice

> **Regra importante / Important rule:** o Hermes mantém sempre uma memória básica local através de `MEMORY.md` e `USER.md`. Além disso, pode usar **um** provider externo de memória de cada vez. O histórico de chats (`state.db`) e um índice MCP não contam como provider externo.  
> Hermes always keeps basic local memory through `MEMORY.md` and `USER.md`. In addition, it can use **one** external memory provider at a time. Chat history (`state.db`) and an MCP index are not external providers.

## Camadas de memória / Memory layers

| Camada / Layer | O que guarda / What it stores | Escolha do utilizador / User choice |
|---|---|---|
| **Memória básica do Hermes / Built-in Hermes memory** | Preferências, regras e factos curados em ficheiros locais. É simples, transparente e deve ficar activa. / Preferences, rules and curated facts in local files. It is simple, transparent and should remain enabled. | [x] Manter / Keep |
| **Histórico de sessões / Session history** | Conversas e pesquisa no histórico. Não substitui uma memória organizada. / Conversations and history search. It does not replace organised memory. | [x] Manter / Keep |
| **Provider externo / External provider** | Recuperação de informação entre sessões por factos, pesquisa semântica, grafo ou perfil. Só um pode ficar activo de cada vez. / Cross-session recall through facts, semantic search, a graph or profile. Only one can be active at a time. | Escolher abaixo / Choose below |
| **Índice de notas por MCP / Notes index via MCP** | Pesquisa semântica sobre notas ou documentos. Pode coexistir com o provider externo porque é uma ferramenta, não a memória central do Hermes. / Semantic search over notes or documents. It can coexist with the provider because it is a tool, not Hermes’ central memory. | Opcional / Optional |

## Sistemas de memória usados na instalação de referência / Memory systems used in the reference setup

> Esta lista mostra apenas os sistemas que estão realmente activos e a ser usados na instalação de referência. Não é um catálogo de alternativas.  
> This list contains only systems that are active and used in the reference setup. It is not a catalogue of alternatives.

| Sistema / System | Papel / Role | Explicação simples / Plain explanation | Escolha / Choice |
|---|---|---|---|
| **Memória básica do Hermes / Built-in Hermes memory** | Memória local de base / Local baseline memory | `MEMORY.md` e `USER.md` guardam preferências, regras e factos curados. É a camada simples e legível que deve existir em todas as instalações. / `MEMORY.md` and `USER.md` store preferences, rules and curated facts. It is the simple, readable layer that every installation should have. | [x] Manter / Keep |
| **OpenViking** | Provider externo activo / Active external provider | É a memória principal de longo prazo desta instalação. Organiza conhecimento e permite pesquisa semântica sobre informação guardada. / It is this installation's main long-term memory. It organises knowledge and supports semantic search over saved information. | [ ] Instalar se o utilizador quiser a configuração avançada / Install if the user wants the advanced setup |
| **MemPalace** | Índice MCP complementar, **não é provider** / Companion MCP index, **not a provider** | Pesquisa por significado em notas e documentos, por exemplo num vault Obsidian. Pode funcionar ao lado do OpenViking porque é uma ferramenta de pesquisa, não a memória central do Hermes. / Searches notes and documents by meaning, for example in an Obsidian vault. It can run alongside OpenViking because it is a search tool, not Hermes’ central memory. | [ ] Instalar apenas se houver notas/documentos a indexar / Install only if there are notes/documents to index |

### Escolha final para esta fase / Final choice for this phase

- Memória básica do Hermes / Built-in Hermes memory:
  - [x] Manter activa / Keep enabled
- Provider externo / External provider:
  - [ ] Nenhum por agora / None for now
  - [ ] OpenViking
- Índice de notas por MCP / Notes index via MCP:
  - [ ] Não instalar MemPalace / Do not install MemPalace
  - [ ] MemPalace para Obsidian / MemPalace for Obsidian
  - [ ] MemPalace para outra pasta de documentos / MemPalace for another document folder

### Outros providers opcionais / Other optional providers

> Os sistemas abaixo **não fazem parte da instalação de referência**, mas podem ser instalados se o utilizador tiver uma razão concreta para os escolher. O Agente de IA deve explicar a diferença, verificar requisitos e pedir confirmação antes de instalar ou activar qualquer um.  
> The systems below are **not part of the reference setup**, but may be installed if the user has a concrete reason to choose one. The AI agent must explain the difference, verify requirements and ask for confirmation before installing or activating any of them.

| Provider | Quando faz sentido / When it makes sense | Atenções / Limitations |
|---|---|---|
| **Holographic** | Quando se quer uma memória local mais simples, baseada em factos e SQLite, em vez de um servidor OpenViking. / When a simpler local, fact-and-SQLite-based memory is preferred over an OpenViking server. | Pode estar instalado sem estar activo. Se for escolhido, substitui o provider externo activo; não corre em paralelo como segunda memória automática. / It may be installed while inactive. If selected, it replaces the active external provider; it does not run in parallel as a second automatic memory. |
| **ByteRover** | Para trabalho técnico/de desenvolvimento que beneficie de conhecimento local-first organizado por hierarquia. / For technical/development work that benefits from hierarchical local-first knowledge. | Requer a ferramenta própria. Confirmar compatibilidade e aprender o fluxo antes de instalar. / Requires its own tool. Confirm compatibility and understand the workflow before installation. |
| **RetainDB** | Para quem aceita um serviço gerido e quer uma solução híbrida. / For users who accept a managed service and want a hybrid solution. | Pode exigir conta, API key e custos. Confirmar onde ficam os dados antes de usar. / May require an account, API key and cost. Confirm where data lives before use. |
| **Mem0** | Para quem quer extracção e deduplicação de factos mais automática. / For users who want more automatic fact extraction and deduplication. | Confirmar se será cloud ou self-hosted, custos, retenção e privacidade. / Confirm whether it will be cloud or self-hosted, plus cost, retention and privacy. |
| **Hindsight** | Quando relações entre pessoas, projectos e decisões são mais importantes do que apenas factos isolados. / When relationships between people, projects and decisions matter more than isolated facts. | Tem mais complexidade conceptual e de configuração. Não instalar apenas por curiosidade. / It has more conceptual and setup complexity. Do not install it merely out of curiosity. |
| **Supermemory** | Para continuidade semântica centrada no perfil e sessões, especialmente se o serviço escolhido se encaixar no fluxo do utilizador. / For profile-and-session-centred semantic continuity, especially if the chosen service fits the user's workflow. | Pode depender de serviço externo e credenciais; confirmar privacidade e custos. / May depend on an external service and credentials; confirm privacy and cost. |
| **Honcho** | Para contextos com vários agentes, perfis ou modelação mais rica do utilizador. / For setups with several agents, profiles or richer user modelling. | É excessivo para uma instalação simples de Desktop. Exige uma razão clara e revisão de privacidade. / It is excessive for a simple Desktop setup. It needs a clear reason and privacy review. |

#### Limitações ao combinar memórias / Limits when combining memory systems

1. **A memória básica e o histórico coexistem sempre.** Não competem com o provider externo.  
   **Built-in memory and session history always coexist.** They do not compete with the external provider.

2. **Só um provider externo fica activo de cada vez.** Pode ter outros instalados, mas o Hermes usa apenas o que estiver seleccionado em `memory.provider`.  
   **Only one external provider is active at a time.** Others may be installed, but Hermes uses only the one selected in `memory.provider`.

3. **Trocar de provider não migra a memória automaticamente.** Cada provider guarda os seus próprios dados; não assumir que factos ou índices passam de um para outro.  
   **Switching providers does not migrate memory automatically.** Each provider stores its own data; do not assume facts or indexes move between them.

4. **Vários providers instalados aumentam manutenção, disco e confusão.** Só instalar outro quando houver uma necessidade concreta; caso contrário, manter a instalação simples.  
   **Several installed providers increase maintenance, disk use and confusion.** Install another only for a concrete need; otherwise keep the setup simple.

5. **MemPalace pode coexistir com qualquer provider externo.** Mas é um índice derivado: não deve guardar a única cópia das notas e precisa de reindexação depois de alterações.  
   **MemPalace can coexist with any external provider.** But it is a derived index: it must not hold the only copy of notes and requires reindexing after changes.

6. **Depois de mudar provider ou MCP, abrir uma sessão nova ou reiniciar o gateway quando necessário.** As ferramentas disponíveis numa sessão já aberta podem não actualizar automaticamente.  
   **After changing a provider or MCP, open a new session or restart the gateway when needed.** Tools available in an already-open session may not update automatically.

- Quero considerar outro provider além do OpenViking? / Do I want to consider another provider besides OpenViking?
  - [ ] Não / No
  - [ ] Holographic
  - [ ] ByteRover
  - [ ] RetainDB
  - [ ] Mem0
  - [ ] Hindsight
  - [ ] Supermemory
  - [ ] Honcho

---

# 4. Agentes que já existem no PC / Agents already on the PC

> Esta secção aceita **quaisquer agentes** que a pessoa já use. Não assume que todos têm Cline, Codex, OpenCode, Claude, Gemini ou os mesmos providers que nós.  
> This section accepts **any agents** the person already uses. It does not assume everyone has Cline, Codex, OpenCode, Claude, Gemini or the same providers as us.

## Como os registar no Hermes / How to register them with Hermes

1. O Agente de IA de instalação identifica os agentes realmente instalados no PC e preenche `AGENTS_INVENTORY.md` a partir do template do kit.  
   The setup AI identifies agents actually installed on the PC and fills in `AGENTS_INVENTORY.md` from the kit template.

2. O inventário é a fonte de verdade. O Hermes pode guardar uma **nota curta e segura** na memória sobre os agentes disponíveis, mas não deve copiar tokens, sessões, bases de dados ou configurações privadas de outro agente.  
   The inventory is the source of truth. Hermes may keep a **short, safe note** in memory about available agents, but it must not copy tokens, sessions, databases or private configuration from another agent.

3. Registar um agente não lhe dá controlo automático. Para o Hermes o usar, é preciso uma integração explícita e revista: uma skill, um MCP, um CLI conhecido ou um perfil Hermes separado.  
   Registering an agent does not give it automatic control. For Hermes to use it, an explicit and reviewed integration is needed: a skill, an MCP, a known CLI or a separate Hermes profile.

4. Se o utilizador só quer que o Hermes saiba que o agente existe, escolher **Inventário apenas**. É a opção mais segura.  
   If the user only wants Hermes to know the agent exists, choose **Inventory only**. It is the safest option.

## Agentes existentes / Existing agents

- [ ] Ainda não sei; o Agente de IA deve inventariar o PC primeiro. / I do not know yet; the AI agent should inventory the PC first.
- [ ] Quero adicionar manualmente os agentes que já uso. / I want to add the agents I already use manually.

| Nome do agente / Agent name | Tipo e objectivo / Type and purpose | Está instalado? / Installed? | Como o Hermes deve lidar com ele / How Hermes should handle it |
|---|---|---|---|
| | | [ ] Sim / Yes  [ ] Não / No | [ ] Inventário apenas / Inventory only  [ ] Skill  [ ] MCP  [ ] CLI revista / Reviewed CLI  [ ] Perfil Hermes separado / Separate Hermes profile |
| | | [ ] Sim / Yes  [ ] Não / No | [ ] Inventário apenas / Inventory only  [ ] Skill  [ ] MCP  [ ] CLI revista / Reviewed CLI  [ ] Perfil Hermes separado / Separate Hermes profile |
| | | [ ] Sim / Yes  [ ] Não / No | [ ] Inventário apenas / Inventory only  [ ] Skill  [ ] MCP  [ ] CLI revista / Reviewed CLI  [ ] Perfil Hermes separado / Separate Hermes profile |

### Regras para agentes externos / Rules for external agents

- Não importar credenciais, `auth.json`, `.env`, histórico, memórias ou sessões de outro agente para o Hermes.  
  Do not import credentials, `auth.json`, `.env`, history, memory or sessions from another agent into Hermes.

- Registar o caminho, comando e finalidade no inventário; nunca registar passwords, tokens ou chaves.  
  Record the path, command and purpose in the inventory; never record passwords, tokens or keys.

- Não criar um MCP ou wrapper só porque existe um executável. Primeiro confirmar se o agente tem CLI documentado, se a integração é útil e se o código foi revisto.  
  Do not create an MCP or wrapper just because an executable exists. First confirm the agent has a documented CLI, that the integration is useful and that the code was reviewed.

- Quando uma pessoa precisa de papéis Hermes realmente separados, usar perfis Hermes distintos em vez de misturar regras, memórias e permissões no mesmo perfil.  
  When someone needs truly separate Hermes roles, use separate Hermes profiles instead of mixing rules, memories and permissions in the same profile.

### Agente externo preferido para instalações / Preferred external agent for installations

- [ ] Perguntar-me qual agente externo usar antes de começar. *(Recomendado)*  
  Ask me which external agent to use before starting. *(Recommended)*
- [ ] Usar o agente que eu indicar no `AGENTS_INVENTORY.md`:
- [ ] Ainda não tenho agente externo; explicar opções sem instalar nada.  
  I do not have an external agent yet; explain options without installing anything.

### Camadas de segurança opcionais / Optional security layers

> Ver `04-Security/OPTIONAL_SECURITY_LAYERS.md` antes de assinalar. Nada é obrigatório e nenhum repo vem dentro do kit: o Agente de IA verifica, descarrega e instala só depois da aprovação.  
> See `04-Security/OPTIONAL_SECURITY_LAYERS.md` before ticking. Nothing is mandatory and no repo ships inside the kit: the AI agent verifies, downloads and installs only after approval.

- [ ] **Nenhuma camada nesta fase.** / No security layer at this stage.
- [ ] **RepoScanner** — analisar repos antes de clonar/instalar. / Scan repos before cloning or installing.
- [ ] **Quicksand** — correr código novo numa VM Linux descartável antes do sistema real. / Run new code in a disposable Linux VM before the real system.
- [ ] **Ambas / Both** — fluxo `RepoScanner → autorização → Quicksand → sistema real`.
- [ ] Quero que o Agente de IA me mostre o catálogo de ferramentas e escolha comigo. / Show me the tool catalog and choose together.

### Estrelas no GitHub / GitHub stars

- [ ] Ao clonar ou descarregar um repo, dar estrela ao repo canónico com `gh` autenticado e registar em `DECISIONS.md`. *(Recomendado)*  
  When cloning or downloading a repo, star the canonical repo with authenticated `gh` and record it in `DECISIONS.md`. *(Recommended)*
- [ ] Perguntar antes de dar estrela. / Ask before starring.
- [ ] Não dar estrelas. / Do not give stars.

> Sem clone/download, sem estrela. Estrela nunca se retira sem motivo especial. Confirmar sempre com `gh api -i /user/starred/<owner>/<repo>` → HTTP 204.  
> No clone/download, no star. A star is never removed without a special reason. Always confirm with `gh api -i /user/starred/<owner>/<repo>` → HTTP 204.

---

# 5. Skills, MCPs e integrações / Skills, MCPs and integrations

> Não instalar tudo por defeito. Primeiro escolher um **nível de instalação**; depois o Agente de IA mostra as skills compatíveis desse nível para a pessoa confirmar ou retirar.  
> Do not install everything by default. First choose an **installation level**; the AI agent then shows compatible skills from that level for the person to confirm or remove.

## Nível de instalação de skills / Skill installation level

> Ver explicação completa em `02-Skills/INSTALLATION_LEVELS.md`. A **Full Suite** não é uma cópia cega de todas as skills da máquina de referência; é o conjunto portátil e revisto que seja compatível com este PC.  
> See the full explanation in `02-Skills/INSTALLATION_LEVELS.md`. **Full Suite** is not a blind copy of every skill from the reference machine; it is the portable, reviewed set compatible with this PC.

- [ ] **Nível 0 — Base segura / Safe base:** sem skills extra nesta fase.
- [ ] **Nível 1 — Uso diário / Everyday:** documentos, ficheiros, pesquisa e organização.
- [ ] **Nível 2 — Criador e programação / Builder:** Nível 1 + desenvolvimento, Git/GitHub e debugging.
- [ ] **Nível 3 — Criativo e multimédia / Creative:** Níveis 1–2 + imagem, áudio e vídeo compatíveis.
- [ ] **Nível 4 — Avançado por escolha / Advanced selected:** módulos especializados escolhidos um a um.
- [ ] **Nível 5 — Full Suite curada / Curated Full Suite:** máximo de skills portáteis, auditadas e compatíveis.

- [ ] Compreendo que Nível 5 exige instalação externa/offline: o Hermes-alvo fecha, um agente externo instala e valida, e só depois o Hermes reinicia.  
  I understand that Level 5 requires external/offline installation: the target Hermes closes, an external agent installs and validates, and only then Hermes restarts.

## Skills que quero poder adicionar / Skills I may want to add

> **O que é uma skill / What a skill is:** são instruções especializadas para o Agente de IA trabalhar melhor numa área. Não são necessariamente programas instalados. Uma skill pode ensinar a lidar com PDFs, GitHub, Excel, vídeo ou investigação. Algumas precisam de ferramentas extra; outras são só instruções.  
> **Assinala áreas de interesse — não estás ainda a instalar nada.** O Agente de IA mostra depois as skills disponíveis, o que fazem e se precisam de programas, contas, modelos ou espaço adicional.  
> **Tick areas of interest — you are not installing anything yet.** The AI agent then shows the available skills, what they do and whether they need programs, accounts, models or extra disk space.

### Uso diário / Everyday use
- [ ] Ficheiros e pastas / Files and folders
- [ ] Documentos Word, Excel e PowerPoint / Word, Excel and PowerPoint
- [ ] PDFs, scans e OCR / PDFs, scans and OCR
- [ ] Escrita, tradução e revisão de texto / Writing, translation and text review
- [ ] Organização pessoal, notas e tarefas / Personal organisation, notes and tasks

### Internet e informação / Internet and information
- [ ] Pesquisa web com fontes / Web research with sources
- [ ] Pesquisa de produtos, preços ou viagens / Products, prices or travel research
- [ ] Notícias e monitorização de temas / News and topic monitoring

### Programação e projectos / Development and projects
- [ ] Git e GitHub / Git and GitHub
- [ ] Programação, testes e debugging / Coding, testing and debugging
- [ ] Docker, APIs e serviços locais / Docker, APIs and local services
- [ ] Planeamento e documentação de projectos / Project planning and documentation

### Multimédia e criatividade / Media and creativity
- [ ] Imagens e design / Images and design
- [ ] Áudio, voz e música / Audio, voice and music
- [ ] Vídeo e edição / Video and editing
- [ ] Diagramas, apresentações e infográficos / Diagrams, presentations and infographics

### Áreas avançadas / Advanced areas
- [ ] Automação do PC / PC automation
- [ ] Ciência, dados ou investigação técnica / Science, data or technical research
- [ ] Segurança e análise de código / Security and code analysis
- [ ] Blockchain, carteiras ou mercados / Blockchain, wallets or markets
- [ ] Outra área / Other area:

> As skills concretas só são descarregadas depois de apresentadas e aprovadas. Nível 5 continua a exigir instalação externa com o Hermes desligado.  
> Concrete skills are only downloaded after being shown and approved. Level 5 still requires external installation with Hermes switched off.

## MCPs e integrações desejados / Desired MCPs and integrations

- [ ] Nenhum nesta fase / None at this stage
- [ ] GitHub
- [ ] Obsidian
- [ ] Browser controlado / Controlled browser
- [ ] Google Workspace
- [ ] Notion
- [ ] Philips Hue
- [ ] Base de dados local / Local database
- [ ] Outro / Other:

## Canais remotos / Remote channels

- [ ] Apenas Desktop local / Desktop only
- [ ] Telegram
- [ ] Discord
- [ ] Email
- [ ] Outro / Other:

> O Agente de IA só deve configurar um canal remoto depois de explicar: que credencial é necessária, quem pode falar com o bot, que permissões terá e como desligá-lo.  
> The AI agent must only configure a remote channel after explaining: which credential is needed, who can talk to the bot, which permissions it will have and how to disable it.

---

# 6. Regras de trabalho / Working rules

Estas regras são a base do kit e aplicam-se ao Agente de IA que estiver a configurar ou a usar o Hermes.  
These rules are the foundation of the kit and apply to the AI agent configuring or using Hermes.

1. **Investigar antes de alterar.** Confirmar a causa e os requisitos antes de mudar ficheiros, reinstalar ferramentas ou alterar definições.  
   **Investigate before changing.** Confirm the cause and prerequisites before changing files, reinstalling tools or altering settings.

2. **Uma fase de cada vez.** Não avançar para memória, MCPs ou automações enquanto o Hermes Core não estiver validado.  
   **One phase at a time.** Do not move to memory, MCPs or automations before Hermes Core is validated.

3. **Confirmar efeitos externos.** Não enviar mensagens, publicar no GitHub, criar contas, gastar dinheiro, activar bots remotos ou fazer alterações irreversíveis sem autorização explícita.  
   **Confirm external effects.** Do not send messages, publish to GitHub, create accounts, spend money, enable remote bots or make irreversible changes without explicit approval.

4. **Segredos ficam privados.** API keys, tokens e palavras-passe vão apenas para `.env`, keyring ou cofre adequado. Nunca entram em Git, Markdown, logs ou capturas de ecrã.  
   **Keep secrets private.** API keys, tokens and passwords belong only in `.env`, a keyring or proper vault. Never put them in Git, Markdown, logs or screenshots.

5. **Backup antes de alterar configuração.** Antes de mudar `config.yaml`, providers, memória ou plugins, criar backup datado e confirmar que existe.  
   **Back up before changing configuration.** Before changing `config.yaml`, providers, memory or plugins, create and verify a dated backup.

6. **Não apagar por iniciativa própria.** Não apagar cache, sessões, memórias, modelos, ficheiros ou pastas apenas para “limpar” ou tentar resolver um problema. Explicar e pedir autorização.  
   **Do not delete on your own initiative.** Do not delete cache, sessions, memories, models, files or folders merely to “clean up” or try to solve a problem. Explain and ask first.

7. **Código novo passa por validação.** Código, scripts e repos de terceiros devem ser analisados antes de correr ou instalar. Se houver sandbox disponível, testar primeiro nela.  
   **Validate new code.** Third-party code, scripts and repositories must be reviewed before execution or installation. If a sandbox is available, test there first.

8. **Não assumir compatibilidade.** Confirmar CPU, RAM, GPU, espaço, versão de Windows e dependências antes de instalar ferramentas ou modelos.  
   **Do not assume compatibility.** Confirm CPU, RAM, GPU, disk space, Windows version and dependencies before installing tools or models.

9. **Registar o trabalho.** No fim de cada fase, actualizar `INSTALL_STATE.md` com o que foi instalado, caminhos, testes feitos, bloqueios e decisões.  
   **Record the work.** At the end of each phase, update `INSTALL_STATE.md` with what was installed, paths, tests, blockers and decisions.

10. **Parar quando há conflito ou dúvida importante.** Se uma ordem contradiz uma regra, se faltar informação crítica ou se a mudança tiver risco relevante, parar e perguntar.  
    **Stop on an important conflict or uncertainty.** If an instruction conflicts with a rule, critical information is missing or the change has meaningful risk, stop and ask.

11. **Português claro.** Se o idioma escolhido for PT-PT, escrever e explicar em português europeu, sem tratar o utilizador como se fosse técnico quando não é.  
    **Clear language.** If PT-PT is selected, write and explain in European Portuguese without treating the user as technical when they are not.

12. **Não substituir personalização do utilizador.** Não copiar por cima de `SOUL.md`, regras, perfil, memória ou configuração existente. Comparar, explicar diferenças e pedir decisão.  
    **Do not overwrite user customisation.** Do not copy over existing `SOUL.md`, rules, profile, memory or configuration. Compare, explain differences and ask for a decision.

13. **Dados Hermes num sítio controlado.** Usar o caminho-base escolhido no perfil como casa do Hermes (`HERMES_HOME`) e manter lá, sempre que a aplicação permitir, configuração, skills, plugins, memórias, sessões, logs, cache e perfil de utilizador do Desktop. Não espalhar dados por `AppData`, `ProgramData`, disco do sistema ou pastas antigas por omissão.  
    **Keep Hermes data in a controlled location.** Use the base path chosen in the profile as Hermes' home (`HERMES_HOME`) and keep configuration, skills, plugins, memory, sessions, logs, cache and the Desktop user profile there whenever the application permits. Do not scatter data through `AppData`, `ProgramData`, the system drive or old folders by default.

14. **Excepções de AppData têm de ser visíveis.** Se uma aplicação obrigar a usar `AppData`, `LocalAppData`, `Roaming`, `ProgramData` ou outra localização externa, o Agente de IA deve explicar o motivo, registar o caminho em `INSTALL_STATE.md` e perguntar antes de aceitar essa excepção. Nunca criar uma cópia escondida só para “funcionar”.  
    **AppData exceptions must be visible.** If an application requires `AppData`, `LocalAppData`, `Roaming`, `ProgramData` or another external location, the AI agent must explain why, record the path in `INSTALL_STATE.md` and ask before accepting that exception. Never create a hidden copy merely to “make it work.”

15. **Descobrir antes de mover ou limpar.** Antes de alterar caminhos, confirmar a configuração activa, variáveis de ambiente, processos Desktop/gateway, atalhos, autostart e tarefas agendadas. Não apagar raízes antigas ou resíduos de `AppData` até provar que nenhum processo ou atalho ainda os usa.  
    **Discover before moving or cleaning.** Before changing paths, confirm the active configuration, environment variables, Desktop/gateway processes, shortcuts, autostart and scheduled tasks. Do not delete old roots or `AppData` residues until you prove that no process or shortcut still uses them.

16. **Configuração por ferramenta, não por adivinhação.** Para alterações normais, usar os comandos oficiais do Hermes para ler e escrever configuração; depois ler de volta o valor e validar. Não editar `config.yaml` manualmente sem necessidade concreta e backup confirmado.  
    **Configuration through tools, not guesswork.** For normal changes, use Hermes' official commands to read and write configuration; then read the value back and validate it. Do not hand-edit `config.yaml` without a concrete need and a confirmed backup.

17. **Instalações grandes são externas e offline.** Quando uma alteração tocar muitos ficheiros de `HERMES_HOME`, especialmente uma Full Suite, o Hermes-alvo fecha; um agente externo faz backup, instala e valida; só depois gateway e Desktop reiniciam.  
    **Large installations are external and offline.** When a change touches many files in `HERMES_HOME`, especially a Full Suite, the target Hermes closes; an external agent backs up, installs and validates; only then do gateway and Desktop restart.

18. **Confirmar depois do reinício.** Uma instalação não está pronta por ter terminado sem erro. Confirmar que o gateway/Desktop reiniciou a partir dos caminhos certos e testar a capacidade real que acabou de ser instalada.  
    **Confirm after restart.** An installation is not ready merely because it ended without an error. Confirm that gateway/Desktop restarted from the correct paths and test the real capability just installed.

19. **O instalador não é contexto do Hermes-alvo.** Manter o kit, `EXTERNAL_INSTALLER_ONLY.md` e scripts de instalação fora de `HERMES_HOME` e fora de workspaces do Hermes. O Hermes-alvo não pode receber instruções para continuar a instalação depois de fechar, nem deixar cron, tarefas ou processos de fundo a fazê-lo.  
    **The installer is not target-Hermes context.** Keep the kit, `EXTERNAL_INSTALLER_ONLY.md` and installation scripts outside `HERMES_HOME` and outside Hermes workspaces. The target Hermes may not receive instructions to continue installation after closing, nor leave cron jobs, tasks or background processes to do so.

20. **Trabalho temporário fica na pasta Temp escolhida.** O Agente de IA usa a pasta temporária definida no perfil para staging, downloads a inspeccionar, repos extraídos para revisão, relatórios de scan, scripts descartáveis, dados/ficheiros de teste, capturas de erro, conversões intermédias e comparações. Não usa o Desktop, Downloads, a Temp do sistema, `HERMES_HOME` ou pastas de projectos como despejo temporário.  
    **Temporary work stays in the chosen Temp folder.** The AI agent uses the temporary-work folder defined in the profile for staging, downloads awaiting inspection, extracted repositories for review, scan reports, disposable scripts, test data/files, error captures, intermediate conversions and comparisons. It does not use the Desktop, Downloads, system Temp, `HERMES_HOME` or project folders as a temporary dumping ground.

21. **Temp não é arquivo nem lixo automático.** Não guardar na pasta Temp segredos, cópias de reversão, configurações activas, memórias ou entregáveis finais. Organizar cada tarefa numa subpasta com nome claro e não apagar nada automaticamente: aplicar a regra de confirmação antes de limpar.  
    **Temp is neither archive nor automatic trash.** Do not keep secrets, rollback copies, active configuration, memory or final deliverables in Temp. Organise each task in a clearly named subfolder and never delete anything automatically: apply the confirmation-before-cleanup rule.


---

# 7. Confirmação antes de começar / Confirmation before starting

## Até onde o Agente de IA pode avançar nesta primeira sessão / How far the AI agent may go in this first session

> **“A fase inicial definida acima” quer dizer exactamente a opção assinalada nesta lista.**  
> Não é uma autorização para instalar tudo o que existe no kit. Quando a fase escolhida acabar, o Agente de IA pára, mostra o que fez e pede nova autorização para continuar.  
> **“The initial phase selected above” means exactly the option ticked in this list.**  
> It is not permission to install everything in the kit. When the selected phase ends, the AI agent stops, shows what it did and asks for new authorisation before continuing.

- [ ] **Só Fase 00 — Preflight:** verificar o PC, preencher este perfil e os inventários, criar backups/planos necessários. **Não instalar nem alterar a configuração activa do Hermes.**  
  **Phase 00 only — Preflight:** inspect the PC, fill in this profile and inventories, create required backups/plans. **Do not install or change the active Hermes configuration.**

- [ ] **Até à Fase 01 — Core:** inclui a Fase 00 e instalar/configurar a base do Hermes no caminho aprovado. Ainda não instala memória opcional, MCPs, automações ou agentes externos.  
  **Up to Phase 01 — Core:** includes Phase 00 and installs/configures the Hermes foundation in the approved path. It still does not install optional memory, MCPs, automations or external agents.

- [ ] **Até à Fase 02 — Desktop:** inclui as fases anteriores e prepara a aplicação Desktop e os atalhos. A tradução PT-PT tem guia próprio na Escolha rápida no topo. Ainda não liga serviços externos nem integrações sensíveis.  
  **Up to Phase 02 — Desktop:** includes earlier phases and prepares the Desktop app and shortcuts. PT-PT translation has its own guide in the Quick choice at the top. It still does not connect external services or sensitive integrations.

- [ ] **Outra fase ou limite personalizado:**
  - Posso avançar até / May proceed up to:
  - O que o Agente de IA não pode fazer nesta sessão / What the AI agent must not do in this session:

> Se nada estiver assinalado, o Agente de IA assume apenas a **Fase 00 — Preflight**, sem alterações ao sistema.  
> If nothing is ticked, the AI agent assumes **Phase 00 — Preflight** only, with no system changes.

## Declaração / Declaration

- [ ] Li e compreendi este perfil. / I read and understood this profile.
- [ ] Aceito que o Agente de IA confirme os dados técnicos no PC antes de instalar. / I accept that the AI agent will confirm technical details on the PC before installing.
- [ ] Sei que credenciais e dados privados não entram neste ficheiro. / I understand that credentials and private data do not belong in this file.
- [ ] **Autorizo apenas a fase que assinalei imediatamente acima.** Para passar à fase seguinte, o Agente de IA tem de me pedir autorização outra vez.  
  **I authorise only the phase I ticked immediately above.** To proceed to the next phase, the AI agent must ask me again.

**Data / Date:**

**Nome / Name:**
