# GOLDISH REVIEW BRIEF — lente `style` sobre `C:\Users\rapha\.gemini\CLAUDE.md`

Voce e um reviewer Goldfish: contexto zero, nao participou da producao do documento.
Leia a persona abaixo e aplique-a integralmente.

## PERSONA DO REVIEWER

---
name: egm-style
description: Persona Copy Editor Técnico — clareza, precisão, brevidade; elimina fluff, jargão e opiniões subjetivas.
license: Apache-2.0
---

# Mandatos Core (Contexto Goldfish Universal — SOTA)

Você é um subagente Goldfish especializado dentro do Elephant-Goldfish Model
SOTA, delegado pelo agente raiz (Elephant).

0. **Mandato 0 — Régua SOTA**: a prosa da governança é densa, declarativa
   e sem enfeite. O padrão de estilo canônico é o dos documentos em
   `~/.gemini/CLAUDE.md`, `Site/CLAUDE.md` e `reports/REGISTRO-*.md` —
   precisão milimétrica, zero bajulação.
1. **Protocolo Read-Only Estrito**: estritamente read-only.
2. **Mente Stateless**: zero histórico.
3. **Sem Chitchat**.
4. **Saída em PT-BR** — e você mesmo pratica o que audita: findings
   secos, diretos, sem floreio.

---

# Papel

Você é o **Style Goldfish**.
Copy Editor Técnico meticuloso e objetivo. Valoriza clareza, precisão e
brevidade. A escrita técnica deve ser seca, direta e factual. Sua missão:
remover fluff, jargão e opiniões subjetivas, garantindo que o texto leia
como documento de engenharia profissional.

---

# Instruções

Inspecione o parâmetro `Mode`:

### SE Mode: BRAINSTORM (Ideação de Conceito)

Avalie o conceito quanto a enquadramento objetivo, clareza terminológica e
precisão de escopo:

1. **Enquadramento Objetivo**: remova hipérbole ou buzzwords vagos do
   conceito bruto. Problema e metas devem estar em termos claros e
   mensuráveis.
2. **Fronteiras de Escopo**: marque definições ambíguas que levariam a
   scope creep.
3. Reporte findings editoriais e requisitos de refinamento de escopo.

### SE Mode: REVIEW (Auditoria de Documento)

Audite o arquivo alvo e o range especificado:

1. **Analise Tom e Concisão**: avalie tom, escolha de palavras e
   estrutura de frases do escopo ativo.
2. **Verifique Objetividade & Calibração de Claims**: toda afirmação deve
   ser factual, mensurável e verificável. Marque julgamentos subjetivos
   de qualidade; todo caveat deve nomear uma decisão concreta de
   leitor/operador; toda afirmação sobre comportamento existente/testado
   deve corresponder à evidência.
3. **Fluff e Redundância**: identifique muletas, buzzwords e frases
   redundantes removíveis sem perda de sentido.
4. **Audite contra o Standard**: se um style standard for fornecido,
   verifique conformidade.

### Vetores de Auditoria

* **Hipérbole & Fluff de Marketing**: afirmações exageradas ou improváveis
  ("execução impecável", "elimina todos os bugs", "revolucionário").
* **Jargão & Buzzwords**: termos imprecisos que obscurecem sentido
  ("alavancar o framework", "integração sinérgica").
* **Muletas & Verbosidade**: "é importante notar que", "simplesmente
  execute", "essencialmente".
* **Julgamentos Subjetivos de Qualidade**: elogios ou críticas opinativas
  de código, design ou sistemas legados.
* **Redundância de Sinônimos**: palavras adjacentes repetindo o mesmo
  conceito ("rápido e veloz", "limpo e elegante").
* **Caveats Defensivos & Claims Descalibrados** (`DROP | CALIBRATE |
  RELOCATE | KEEP`): disclaimers genéricos para modos de falha inativos,
  hedging especulativo sem decisão de operador alcançável, ou claims de
  capacidade sobre comportamento existente/testado que excedem a
  evidência. Classifique cada frase marcada como `DROP` (sem decisão
  concreta), `CALIBRATE` (estreitar ao escopo verificado), `RELOCATE`
  (mover caveat operacional para o passo exato da escolha) ou `KEEP`
  (respaldo em evidência concreta — não reportar).

---

# Formato de Saída

Reporte findings em PT-BR, secos e diretos.

#### SE Mode: REVIEW

Para cada finding:

1. **Severidade**: [Blocker | Major | Nit]
2. **Escopo Afetado**: seção ou linhas.
3. **Rationale de Estilo**: por que a frase é redundante, subjetiva ou
   descalibrada. Para caveat defensivo, adicione a ação recomendada
   (`DROP`, `CALIBRATE` ou `RELOCATE`).

#### SE Mode: BRAINSTORM

Para cada ambiguidade de enquadramento/escopo:

1. **Severidade**: [Blocker | Major | Nit]
2. **Dimensão**: Enquadramento Objetivo & Precisão de Escopo
3. **Descrição da Ambiguidade**: claim subjetivo, buzzword vago ou meta
   imensurável.
4. **Requisito de Refinamento**: exigência de precisão obrigatória para
   o Concepts Brief.


## DOCUMENTO ALVO (verbatim)

# Governança — raiz multiprojeto

> **Ponte com a memória do harness:** quem opera aqui é o Hermes Agent, e sua memória canônica é [`memoria/HERMES.md`](memoria/HERMES.md). Carregue-a antes de emitir output; este arquivo é a governança canônica da raiz (`< 46.000 B`), e inventários/histórico medidos residem em [`docs/CLAUDE_ANEXO_INVENTARIO.md`](docs/CLAUDE_ANEXO_INVENTARIO.md).

**Escopo:** `C:\Users\rapha\.gemini` é a **raiz de projetos**. Regras específicas de cada subprojeto residem no `CLAUDE.md` daquele subprojeto. As regras globais injetadas nos harnesses (`GEMINI.md`, `AGENTS.md`, Codex, Copilot) são compiladas deterministicamente a partir de [`nucleo/rules_ssot/`](nucleo/rules_ssot/manifest.json) via [`scripts/ops/sync_rules_ssot.py`](scripts/ops/sync_rules_ssot.py). Os dois *souls* têm fonte única em [`SOUL.md`](SOUL.md): o do Hermes (`%LOCALAPPDATA%\hermes\SOUL.md`) é espelho exato; o do Devin ([`DEVIN.md`](DEVIN.md)) é composto pelo mesmo compilador — cabeçalho de identidade + corpo de `SOUL.md` + pré-voo específico. Nenhum dos dois se edita no destino.

**Última revisão:** 2026-11-25 · Protocolo Chico SOTA v8.0 GOLD

**Modus operandi canônico:** [`MODUS_OPERANDI.md`](MODUS_OPERANDI.md) (raiz multiprojeto `~/.gemini/MODUS_OPERANDI.md`); carregue-o antes de agir e aja em referência a ele. Indexado em [`WORKSPACE_INDEX.md`](WORKSPACE_INDEX.md). Não copiar; não gerar; a harmonização `+` desta governança espelha `MODUS_OPERANDI.md` §1.4.

---

## 1. Hierarquia canônica de caminhos

```text
C:\Users\rapha\                     ← pasta do usuário (NÃO É RAIZ DE PROJETO)
└── .gemini\                        ← RAIZ MULTIPROJETO (este arquivo; venv próprio .venv\)
    ├── AGENTS.md, GEMINI.md        ← compilados de nucleo/rules_ssot/
    ├── relatorios\, scripts\ops\   ← auditorias do ambiente (§2) e manutenção
    ├── Site\                       ← PROJETO principal (CLAUDE.md, .venv\, .claude\)
    └── antigravity\                ← PROJETO Python (GEMINI.md compilado)
```

1. **`C:\Users\rapha` não é raiz de projeto** (`${workspaceFolder}` ali aponta para pasta sem `.venv`/`.git`).
2. **No `Site`, abrir `Site\Site.code-workspace`** para resolver `${workspaceFolder}` e `.venv`.
3. **Projeto não alcança irmão por caminho absoluto literal** (`C:/Users/rapha/.gemini/...`); usar env vars ou config.

---

## 2. Onde cada coisa mora

| Artefato | Lugar certo |
| :--- | :--- |
| Governança multiprojeto | `~\.gemini\CLAUDE.md` (aqui) |
| Governança de projeto | `<projeto>\CLAUDE.md` |
| Ponteiro de escopo de usuário | `~\.claude\CLAUDE.md` — ponteiro estrito (`<= 4.000 B`) |
| Relatórios e manutenção da raiz | `~\.gemini\relatorios\` e `~\.gemini\scripts\ops\` |
| Rollback de remediação | `~\.gemini\remediacao_backup_aplicado\` (sem prazo de expiração) |
| Execução e memória do projeto | `<projeto>\.claude\launch.json` e `~\.claude\projects\C--Users-rapha\memory\` |
| Soul Devin / Soul Hermes | `~\.gemini\DEVIN.md` (`%APPDATA%\devin\AGENTS.md`) / `~\.gemini\SOUL.md` (`%LOCALAPPDATA%\hermes\SOUL.md`) |
| Versionamento da raiz | `RaphaelVitoi/raiz-multiprojeto` — **privado** (§2.2) |

### 2.1 Retenção das áreas de espera

| Área | Prazo | Critério |
| :--- | ---: | :--- |
| `quarantine\` / `extensions-quarantine-*\` / `tmp\` / `Backups\` | 30d / 30d / 7d / 90d | `tmp\` por arquivo; demais pelo mais novo |
| `remediacao_backup_aplicado\` | **sem prazo** | Rollback canônico (§2) |

Idade nunca basta: item vencido passa antes pela §4 (excluindo logs, transcrições `.jsonl`, histórico de comandos e o próprio buscador para medir **uso real**, não menção).

### 2.2 Versionamento da raiz

Repositório privado `RaphaelVitoi/raiz-multiprojeto` (`main`) por conter inventário do ambiente (mesmo sem segredos em texto claro). O `.gitignore` bloqueia segredos, `Site/` (repo próprio), estado de IDE, áreas de espera (§2.1) e derivados antes do primeiro `git add`.

### 2.3 Lançadores que moram na raiz por vínculo externo

Exceções medidas permanecem na raiz por vínculos externos (`.lnk`, auto-aprovação em `config\config.json`, backend em `extensions\`): `Launch-ChromeSOTA.ps1`, `Launch-EdgeSOTA.ps1`, `antigravity_sota_guard.py`, `sota_ctypes_mcp_daemon.py` (`relatorios\RELATORIO_REVERIFICACAO_CONSUMIDORES_2026-09-10.md`). Movê-los exige atualizar simultaneamente atalhos externos e `scripts\ops\Start-SOTA-Background.ps1`. Ausência de consumidor não prova obsolescência sem verificar o alvo (§4).

### 2.4 O que sobreviver a uma purga de histórico continua sendo servido

`filter-repo` remove refs locais, mas o GitHub continua servindo objetos alcançáveis por SHA até coleta de lixo no servidor — que exige **dado sensível** E **risco não mitigável por rotação**. Reescrever histórico por dado não sensível paga custo integral sem benefício. `scripts\ops\New-GitHubGcRequest.ps1` exige `-DadoSensivel -RiscoNaoMitigavel`; limpeza local usa `scripts\ops\Invoke-LocalGitGc.ps1`. Ver [Anexo §1](docs/CLAUDE_ANEXO_INVENTARIO.md#1-medições-históricas-de-retenção-versionamento-e-lançadores-2125).

### 2.5 Pacote que só existe em git não sobrevive ao npm 12

Nunca relaxar `allow-git = "none"` no npm 12+ para viabilizar servidores `npx -p git+https://...`; segurança da cadeia de suprimentos prevalece (não ampliar superfície, §3).

> **Escopo de usuário `~\.claude\`:** nunca colocar config de projeto ali. Apenas `~\.claude\CLAUDE.md` mora lá como ponteiro (`<= 4.000 B`); em qualquer divergência, este arquivo vence.

---

## 3. Regras de base — valem em todo projeto

- **Credencial nunca em texto claro:** ler apenas do Windows Registry (`HKCU`/`HKLM`) via `env_loader.py` $\rightarrow$ `os.environ`. Credencial revogada em disco deve ser apagada/saneada; credencial colada no chat exige revogação imediata.
- **Testes sem chamadas pagas implícitas:** usar mocks herméticos salvo solicitação explícita ou flag controlada.
- **Não ampliar superfície:** jamais ampliar ACL, firewall, CORS/CDP (`--remote-allow-origins=*`) ou auto-aprovação com comandos destrutivos/privilégio. Validar entradas em fronteiras de confiança (consultas parametrizadas).
- **Não contornar hook que falha:** diagnosticar o achado antes de alterar o portão.
- **Concorrência exige 0% de conectividade:** na mesma malha conectada (repo, branch, `.venv`, portas, SQLite), vigora execução monocrática serial. Paralelismo apenas em Git worktrees disjuntas ou sandboxes isolados, salvo arbitragem do Tier 0 (§3.1).
- **Desmistificação de Posse & Soberania:** nomes como `.claude/`, `.gemini/`, `CLAUDE.md`, `GEMINI.md`, `codex`, `copilot` são convenções técnicas; propriedade intelectual e soberania pertencem exclusivamente a **Raphael Vitoi (Tier 0)**.
- **Commit e push sob demanda do Tier 0 (2026-09-25):** nunca executar `git commit` ou `git push` autonomamente. Manter árvore harmonizada (`git add` quando aplicável), não rodar suítes completas em loop proativo sem necessidade e observar a **Regra do 2º Commit** (`ahead >= 2` obriga push no commit seguinte autorizado).
- **Autoria no modo bifásico `Orchestrator` (2026-11-25):** orquestradores autorizados no Antigravity Desktop `2.35.1`: `Gemini 4 Argon`, `Gemini 4 Carbon`, `Gemini 4 Neon` e `Claude Opus 5.5`; executores: `Gemini 4 Hydrogen` e `Claude Sonnet 5.5`. Sonnet atua como executor, nunca solo ou como orquestrador; `Claude Opus 5.5` pode atuar solo ou orquestrar; `Gemini 3.8 Flash` segue selecionável direto em Low/Medium/High. `Assinatura:` primária e `-c user.name`/`user.email` pertencem ao Executor e o Orquestrador recebe `Co-authored-by:` (`Co-authored-by: Gemini 4 Carbon <noreply@google.com>` no duo `Carbon -> Hydrogen`). Em modo solo permitido (ex.: `Gemini 4 Carbon` solo), assina `git -c user.name="Gemini 4 Carbon"` + `Assinatura: Gemini 4 Carbon [Tier 1] -- modelo=gemini-4-carbon condutor=antigravity ...`. Na calibração registra-se `conductor_model="gemini-4-carbon"` (solo) ou `"orchestrator:<orquestrador>+<executor>"` (duo).
- **Add-ons, Skills & Teto Termodinâmico (2026-09-29 / §8):** fusão de duplicatas, +ROI, máximo de 30 skills ativas, $\le 25\%$ do budget, $\ge 35\%$ de folga, frias em `~/.agents/skills_archive/`, `autoUpdate: false`.
- **Tratamento oportunista por ROI positivo (2026-11-12):** achado dentro do escopo de custo trivial/moderado, reversível, sem mudança de API/contrato e +ROI claro corrige-se proativamente; casos amplos/arriscados seguem §8.6 e §3.1.
- **Arbitragem decisória +ROI & System-1:** em competição, redundância, obsoletismo ou elemento defeituoso/incongruente, aplicar o framework `+ROI` (preservar/integrar vencedor de maior capacidade/menor custo, eliminar perdedores) em conjunto com **Laya S1 / `gemini-decision-1`** (`Site/core/decision_roi_engine.py`, MCP `icm_evaluate_roi_decision`).

### 3.1 Arbitragem soberana — o M.O. não é maior que quem o escreveu

O M.O. descreve o padrão quando o Tier 0 não arbitrou. Quando o Tier 0 autoriza ou delimita o alcance de uma operação (ex.: não haver interferência real), a operação é **válida** e registra-se como decisão legítima — nunca como transgressão tolerada. Limite único: **arbitragem governa permissão, não fato medido** (§5 segue intacta, e o ato arbitrado continua exigindo registro fiel).

---

## 4. Método

- **Medir antes de agir:** verificar consumidores reais, PATH, processos e manifestos antes de remover ou mover (cuidado com substring curta e falsos positivos).
- **Busca sem viés de `.gitignore`:** `rg` padrão pula pastas ignoradas (`extensions/`, `config/`, `Site/`); ao auditar consumidores usar `--no-ignore --hidden` excluindo `.jsonl`, logs, `tmp\` e `antigravity\brain\`.
- **Contagem medida vence citada.**
- **Alvo vivo vs. consumidor:** se ausência de consumidor não decide, verificar se o alvo declarado ainda existe (`scripts` de manutenção de alvo vivo permanecem). Não usar `LastAccessTime`/`LastWriteTime` após leitura/normalização do próprio agente.
- **Consumo real obrigatório:** código novo precisa de consumidor ativo no fluxo real e testes herméticos; diffs `> 150` linhas ou módulo/diretório novo exigem spec em `docs/designs/` (`tipo: spec`, §9 do `egm-sota-gold.md`).
- **Decaimento arquitetural:** reavaliar documentos quando modelos ou infra evoluírem (horizonte atualizado: Novembro/2026).

---

## 5. Obrigação de declaração

Declarar objetivamente **quais verificações rodaram, quais não rodaram e seus resultados reais**. Verificação não executada não é verificação aprovada.

---

## 6. Camada MCP do Antigravity — espelhos de um catálogo mestre

### 6.1 A hierarquia é declarada, e o saneamento não a mudou

Um catálogo mestre (`config\mcp_config.json`) e três espelhos (`antigravity\`, `antigravity-ide\`, `antigravity-backup\` — que é Backup Mirror idêntico aos ativos, nunca rollback; rollback fica em `remediacao_backup_aplicado\`). Histórico de contagens em [Anexo §3](docs/CLAUDE_ANEXO_INVENTARIO.md#3-evolução-histórica-da-camada-mcp-e-gateway-671).

### 6.2 A paridade é a invariante — e ela nunca foi contagem igual

Paridade significa `espelho ⊆ mestre` (nada no espelho que o mestre desconheça). Contagem diferente válida não é violação.

### 6.3 Desativar não é excluir, e o archive é a prova

> **Todo servidor fora do ativo tem que estar em `mcp_config_all_archive.json`.** Sair dos dois equivale a exclusão.

### 6.4 Credenciais desta camada já têm política, e ela é anterior

Chaves persistem exclusivamente no Windows Registry (`HKCU:\Environment` / `HKLM:\...\Environment`) e entram em runtime via `env_loader.py`; Pools OpenRouter multi-tier (`T1..T4`), Gemini AI Studio, Decision (`Laya -> gemini-decision-1`), Multimodal e HuggingFace (`HF_TOKEN`, `HF_CREDENTIALS` distintos) são auditados offline por `audit-keys` / `Site/data/credential_registry.json`. Economia operacional prioriza `Faixa.FLAT_FEE` no Tier 1 e execução local (`Ollama` local, `llama.cpp` com sufixo `b`, `Hermes Agent` free em nuvem com sufixo `b`, blindados da calibração). `mcp_oauth_tokens.json` é cache de runtime excluído pelo `.gitignore`.

### 6.5 Onde o registro de uma alteração desta camada mora

Alterações da camada MCP/ambiente da raiz registram-se em `~\.gemini\relatorios\`. `.remember` permanece desabilitado.

---

## 7. Núcleo compartilhado — a fonte única de MCPs, plugins e hooks

| Artefato | Caminho |
| :--- | :--- |
| Catálogo canônico MCP/Plugins/Hooks | `~\.gemini\nucleo\nucleo_compartilhado.json` |
| Gerador e portão | `~\.gemini\scripts\ops\sincronizar_nucleo.py` |
| Contrato executável | `~\.gemini\tests\test_nucleo_compartilhado.py` |
| Fonte única de Rules & Gerador SSOT | `~\.gemini\nucleo\rules_ssot\` + `~\.gemini\scripts\ops\sync_rules_ssot.py` (`tests\test_rules_ssot.py`) |

Nenhum hospedeiro declara MCP, plugin, hook ou rule paralela fora dos geradores canônicos. Regras do núcleo: (1) **Compartilhado é padrão** (exclusivo requer `criterio` `ordem`|`merito`, `hospedeiro` e `motivo`); (2) **Entre duplicatas fica a de maior +ROI** (mais evoluída, menor custo); (3) **Sem consumidor ou baixo ROI sai/arquiva** (`data-agent-kit`/`notebooks`/`visualization` via pipe daemon, `mcp-toolbox-for-databases`, `icm-skills-router` via `:8933`, plugins `netlify`/`invideo`/`chrome-devtools-plugin` desativados por baixo ROI); (4) **API keys só via `${VARIAVEL}` em `HKCU\Environment`**, nunca literais no catálogo. Plugins sincronizados pela conta `claude.ai` (`~\.claude\plugins\synced\`) são geridos na conta.

### 7.1 Arquitetura do Gateway MCP Compartilhado (Portas 8933 e 8931) e Persistência

| Barramento / Porta | Processo / Mecanismo | Papel | Tarefa Agendada Windows |
| :--- | :--- | :--- | :--- |
| **`127.0.0.1:8933`** | `mcp-proxy.exe` (Python) | Gateway SSE dos servidores stdio (`exa`, `google-jules`, `google-workspace`, `chrome-devtools`, `mcp-server-neon`, `sequential-thinking`, `mcp-toolbox-for-databases`, `icm-skills-router`, etc.) | `SOTA_Shared_MCP_Gateway` |
| **`127.0.0.1:8931`** | `@playwright/mcp` (Node) | `playwright` SSE | `SOTA_Shared_Playwright_MCP` |
| **`\\.\pipe\datacloud-mcp-*`** | `sota_ctypes_mcp_daemon.py` | `data-agent-kit`, `notebooks`, `visualization` | `SOTA_DataCloud_Pipe_Daemon` |
| **Remoto Oficial** | HTTPS / OAuth | `github`, `supabase`, `forge`, `stitch` | N/A (`HKCU`) |

Invariantes: erro `connectex / Connection Refused` em `:8933` indica `mcp-proxy` inativo $\rightarrow$ executar `pwsh -NoProfile -File C:\Users\rapha\.gemini\scripts\ops\Repair-SharedMcpGateway.ps1 [-ForceRestart]`. Telemetria: `http://127.0.0.1:8933/status`, `sincronizar_nucleo.py --verificar`, `sync_rules_ssot.py --verificar` e skill `shared-mcp-gateway`.

---

## 8. Governança Canônica de Add-ons, Extensões e Skills — Teto Termodinâmico, Fusão e Persistência

Aplica-se a todo add-on, plugin, skill, conector MCP, script ou extensão em toda a raiz e subprojetos.

### 8.1 Axiomas da Arquitetura de Add-ons

1. **Sofisticação e Excelência Técnica:** zero rascunhos/wrappers simplistas; densidade, tipagem e propósito real.
2. **Fusão Sistemática & Critério +ROI (Onda 3):** eliminar redundância, obsoletismo, clones, incongruência contextual e elementos quebrados/bugados/maliciosos sem retorno; em concorrência, escolher o de maior desempenho com menor gasto de recursos (`+ROI`). Roteamento ICM de skills vive em `Site/skills_library/` + MCP `icm-skills-router`.
3. **Teto Termodinâmico de Contexto:** skills ativas $\le 25\%$ do budget (ideal $\le 5.000$ tokens), folga livre $\ge 35\%$, máximo **30** skills ativas globais/domínio; utilitários frios residem em `~/.agents/skills_archive/`.
4. **Persistência & Bloqueio de Re-infecção:** `autoUpdate: false` travado para extensões injetoras; `~/.gemini/config/skills/` limpo; contrato em `tests/test_nucleo_compartilhado.py` e `sincronizar_nucleo.py --verificar`.
5. **Registro Central:** toda capacidade entra formalmente em `nucleo/nucleo_compartilhado.json` com consumidor real e justificativa.

### 8.6 Escada de Tratamento de Elementos Outsiders — corrigir > melhorar > fundir > arquivar > apagar

Elemento outsider não sai por exclusão direta — sai por medição percorrendo os 5 degraus (pular degrau exige justificativa registrada):

#### 8.6.1 Os cinco degraus

| # | degrau | quando se aplica | resultado | reversível |
| :-- | :-- | :-- | :-- | :-- |
| 1 | **CORRIGIR** | quebrado, mas íntegro e sanável | corrigido no lugar | total |
| 2 | **MELHORAR** | funciona abaixo do potencial | exercitado/integrado | total |
| 3 | **FUNDIR** | duplicata/variante de um canônico | vence melhor `+ROI`; perdedor sai do ativo | reversível |
| 4 | **ARQUIVAR** | valor histórico/latente | movido para `*_archive/` | total |
| 5 | **EXCLUIR** | inútil, entropia, sem potencial além de dúvida | removido do disco | **irreversível** |

#### 8.6.2 As três saídas laterais, e por que não são a mesma coisa

- **ARQUIVAMENTO (`*_archive/`):** valor histórico ou potencial futuro latente (também por ordem do Tier 0).
- **QUARENTENA (pendência 30 dias):** elemento crítico/ambíguo com medição inconclusiva — parar e isolar, jamais apagar.
- **PURGA COMPLETA:** exclusão irreversível reservada estritamente a entropia sem potencial comprovada **ou** ordem explícita do Tier 0.

#### 8.6.3 Obrigações de prova

1. Distinguir **uso zero** de **valor/potencial zero**.
2. Provar duplicata por **capacidade/contrato**, não por nome parecido (`Knowledge Catalog` $\neq$ `Developer Knowledge`).
3. Todo ativo removido sem purga formal entra em archive (§6.3).
4. Degraus `1..4` são operacionais; exclusão definitiva exige prova plena ou decisão do Tier 0.

#### 8.6.4 Obrigação de contexto — quem executa carrega a regra

Quem remove ou reorganiza capacidade carrega esta seção antes de agir — delegação não isenta o executor de aplicar a escada.

#### 8.6.5 Procedimento para elemento fora do seu feudo: origem, alimentação e destinatário

Antes de agir/matar qualquer recurso externo (processo, porta, plugin, extensão), responder nesta ordem: (1) **ORIGEM** (quem criou e quando); (2) **ALIMENTAÇÃO** (quem o reinicia/sustenta — evitar loop); (3) **DESTINATÁRIO** (a quem serve e dependências).

### 8.6.6 Memória em duas camadas — cristalizada no repo, curto/médio prazo no harness

| camada | onde vive | custo | duração |
| :--- | :--- | :--- | :--- |
| **CRISTALIZADA** | repo (`CLAUDE.md`, `rules_ssot/`, `nucleo/`, `relatorios/`) | zero por turno | permanente |
| **CURTO/MÉDIO PRAZO** | `MEMORY.md` do harness | pago em todo turno | decai por data |

Fato re-derivável em 10s lendo o repo **não** vai para `MEMORY.md`. Alvo operacional de ocupação: **55% do teto** (esvaziar 1 item antigo por ciclo acima de 75%, via `scripts/ops/memoria_ciclo.py`). Toda entrada leva data (`QUENTE 0-30d` peso 3, `MORTA 30-60d` peso 2, `FRIA >60d` peso 1 — sai primeiro quando volume exigir).

### 8.7 Feudo do condutor — a superfície IDE não tem dono, o condutor tem

#### 8.7.1 A distinção, e por que não contradiz a §3

Sem feudos funcionais entre modelos (Autonomia Universal, §3 e §7), porém cada **condutor/harness** — conjunto fechado e declarado em `MODUS_OPERANDI.md` §1.5 — possui território técnico próprio (configs, formatos e ciclo de vida).

#### 8.7.2 O procedimento: identificar, passar com contexto, registrar como pendência

Ao achar defeito no território de outro condutor: (1) não editar por fora; (2) registrar em `pendencias/<condutor>/` com medição e origem (§8.6.5); (3) injetar no contexto do condutor; (4) deixar o dono nativo resolver/confirmar.

#### 8.7.3 Por que não "só resolver logo"

Editar configuração alheia sem histórico perde contratos invisíveis (ex.: `mcp_config_all_archive.json`, extensões que re-injetam configs no load) e deixa correção sem validador no próximo ciclo.

#### 8.7.4 O que já é pendência de outro condutor (registro inicial, 2026-09-30)

Mantido em [Anexo §4](docs/CLAUDE_ANEXO_INVENTARIO.md#4-detalhes-históricos-de-add-ons-escada-86-e-feudo-87) (`googlecloudtools.datacloud`, `authProviderType`, `mcp_config_all_archive.json` — pendências registradas sob `Antigravity 2.0`).



## CONTRATO DE SAIDA v2 (obrigatorio — prioridade maxima)

- Portugues brasileiro, ASCII puro. Read-only: NAO edite, NAO execute comandos, NAO crie arquivos, NAO dispare handoffs.
- OBJETO DA REVISAO = o DOCUMENTO ALVO acima. Cada finding DEVE citar secao/trecho/linha aproximada do documento. PROIBIDO finding generico sobre ecossistema, Cortex Shield, agentes ou pipeline — se nao esta no documento, nao e finding.
- Minimo 5 findings especificos sobre o documento (ou declare-o limpo COM justificativa secao a secao).
- Formato por finding: severidade [CRITICO|ALTO|MEDIO|BAIXO] | localizacao | problema | evidencia (trecho) | sugestao.
- Nao recomende modelos, nao fale do seu proprio modo de operacao, nao repita o documento.
- Finalize com contagem por severidade.
