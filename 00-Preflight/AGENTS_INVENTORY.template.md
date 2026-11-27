# Registo de Agentes no PC / Agents Inventory on This PC

> **Fonte de verdade / Source of truth**  
> Este ficheiro é a lista completa dos agentes de IA que existem nesta máquina. Não é preciso terem os mesmos agentes da instalação de referência.  
> This file is the complete list of AI agents available on this machine. They do not need to match the agents in the reference setup.
>
> **Segurança / Security**  
> Não escrever tokens, passwords, API keys, conteúdo de `.env`, sessões, cookies, caminhos de cofres ou mensagens privadas.  
> Do not write tokens, passwords, API keys, `.env` content, sessions, cookies, vault paths or private messages.

---

## Como o Hermes deve usar este registo / How Hermes should use this inventory

1. O Agente de IA de instalação confirma primeiro se cada agente existe mesmo no PC. Não assume que um programa está instalado apenas porque foi mencionado pelo utilizador.  
   The setup AI first confirms that each agent really exists on the PC. It does not assume a program is installed merely because the user mentioned it.

2. Depois de o utilizador aprovar a lista, o Agente de IA acrescenta uma versão curta e sem segredos à secção `## Agentes locais disponíveis` do `MEMORY.md`. Isto dá contexto ao Hermes sem transformar a memória numa cópia de configurações privadas.  
   After the user approves the list, the AI agent adds a short, secret-free version to the `## Agentes locais disponíveis` section of `MEMORY.md`. This gives Hermes context without turning memory into a copy of private configuration.

3. Se existir um provider externo de memória activo, o Agente de IA pode guardar os mesmos factos curtos nesse provider, mas apenas depois de confirmar que o utilizador quer essa persistência.  
   If an external memory provider is active, the AI agent may store the same short facts in that provider, but only after confirming the user wants that persistence.

4. Registar um agente não cria uma integração nem permite que o Hermes o controle. Para isso, é preciso uma decisão separada: inventário apenas, skill, MCP, CLI revista ou perfil Hermes separado.  
   Registering an agent does not create an integration or let Hermes control it. That needs a separate decision: inventory only, skill, MCP, reviewed CLI or a separate Hermes profile.

---

## Agentes detectados / Detected agents

| Nome / Name | Tipo / Type | O que faz / What it does | Como é aberto / How it is launched | Estado / Status | Integração aprovada / Approved integration |
|---|---|---|---|---|---|
| | Desktop / CLI / IDE / serviço local | | Caminho ou comando sem segredos / Path or command without secrets | [ ] Detectado / Detected  [ ] Testado / Tested | [ ] Inventário apenas / Inventory only  [ ] Skill  [ ] MCP  [ ] CLI revista / Reviewed CLI  [ ] Perfil Hermes / Hermes profile |
| | Desktop / CLI / IDE / serviço local | | Caminho ou comando sem segredos / Path or command without secrets | [ ] Detectado / Detected  [ ] Testado / Tested | [ ] Inventário apenas / Inventory only  [ ] Skill  [ ] MCP  [ ] CLI revista / Reviewed CLI  [ ] Perfil Hermes / Hermes profile |
| | Desktop / CLI / IDE / serviço local | | Caminho ou comando sem segredos / Path or command without secrets | [ ] Detectado / Detected  [ ] Testado / Tested | [ ] Inventário apenas / Inventory only  [ ] Skill  [ ] MCP  [ ] CLI revista / Reviewed CLI  [ ] Perfil Hermes / Hermes profile |
| | Desktop / CLI / IDE / serviço local | | Caminho ou comando sem segredos / Path or command without secrets | [ ] Detectado / Detected  [ ] Testado / Tested | [ ] Inventário apenas / Inventory only  [ ] Skill  [ ] MCP  [ ] CLI revista / Reviewed CLI  [ ] Perfil Hermes / Hermes profile |

---

## Decisão por agente / Decision per agent

Para cada agente, preencher apenas o bloco necessário.  
For each agent, fill only the block that applies.

### [NOME DO AGENTE / AGENT NAME]

- Finalidade principal / Main purpose:
- É usado para / It is used for:
- Limites importantes / Important limits:
- Provider/modelo habitual, se for relevante / Usual provider/model, if relevant:
- Dados que o Hermes pode saber / Data Hermes may know:
  - [ ] Nome e finalidade / Name and purpose
  - [ ] Comando/caminho de arranque sem segredos / Secret-free launch command/path
  - [ ] Capacidades disponíveis / Available capabilities
  - [ ] Nada além de que está instalado / Nothing beyond the fact that it is installed
- Dados que o Hermes não pode copiar / Data Hermes must not copy:
  - [x] Tokens, passwords e API keys / Tokens, passwords and API keys
  - [x] Ficheiros `.env` e `auth.json` / `.env` and `auth.json` files
  - [x] Conversas, sessões e bases de dados / Conversations, sessions and databases
  - [x] Projectos ou ficheiros privados sem autorização / Private projects or files without permission
- Modo de integração escolhido / Chosen integration mode:
  - [ ] Inventário apenas / Inventory only
  - [ ] Skill que explica como trabalhar com ele / Skill explaining how to work with it
  - [ ] MCP, depois de revisão de segurança e necessidade real / MCP, after security review and real need
  - [ ] CLI, depois de validar comandos e permissões / CLI, after validating commands and permissions
  - [ ] Perfil Hermes separado, se for outro papel do próprio Hermes / Separate Hermes profile, if it is another Hermes role

---

## Regras de manutenção / Maintenance rules

- Actualizar este ficheiro quando um agente é instalado, removido, muda de caminho ou deixa de ser usado.  
  Update this file when an agent is installed, removed, changes path or stops being used.

- O `MEMORY.md` recebe apenas um resumo curto: nome, finalidade e modo de integração aprovado.  
  `MEMORY.md` receives only a short summary: name, purpose and approved integration mode.

- Se o agente tiver integração activa com Hermes, guardar também onde está a documentação e como testar a ligação.  
  If the agent has an active Hermes integration, also record where its documentation is and how to test the connection.

- Nunca activar uma integração remota, um MCP, automação ou acesso a credenciais só porque o agente aparece nesta lista.  
  Never enable a remote integration, MCP, automation or credential access merely because an agent appears in this list.
