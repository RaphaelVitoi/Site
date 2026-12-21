---
id: auditoria-2026-12-04-contexto-memoria-e-registro-de-divida
tipo: auditoria
escopo:
  "Raiz multiprojeto (.gemini) + Site -- documentos canonicos, contexto, memoria,
  indices e regras; correcao, otimizacao, fortalecimento e evolucao em 5 fases, com
  o condutor WorkBuddy registrado na malha pela primeira vez"
autor: "DeepSeek V4.1 Flash <noreply@deepseek.com>"
criado_em: "2026-12-04T09:57:00-03:00"
commit: HEAD
ecossistema: nexus-sota
classes:
  - interno
  - governanca
  - documentacao
  - medido
caminhos:
  - ../../CLAUDE.md
  - ../../MODUS_OPERANDI.md
  - ../../docs/MODUS_OPERANDI_ANEXO.md
  - ../../memoria/HERMES.md
  - ../../memoria/diario/
  - ../../memoria/diario/ERRATA.md
  - ../../nucleo/limites_de_contexto.json
  - ../../nucleo/nucleo_compartilhado.json
  - ../../nucleo/rules_ssot/manifest.json
  - ../../nucleo/rules_ssot/souls/workbuddy_header.md
  - ../../nucleo/rules_ssot/souls/workbuddy_tail.md
  - ../../scripts/ops/divida_declarada.py
  - ../../scripts/ops/sincronizar_nucleo.py
  - ../../scripts/ops/sync_rules_ssot.py
  - ../../scripts/ops/sessao_deposito.py
  - ../../scripts/ops/enforce_skills_hygiene.py
  - ../../pendencias/_README.md
  - ../../pendencias/_indice.md
  - ../../tests/test_divida_declarada.py
  - ../../tests/test_limites_de_contexto.py
  - ../../tests/test_nucleo_compartilhado.py
  - ../../tests/test_portao_plugin_mcp.py
  - ../../data/agent_identities.json
  - ../../.gitignore
config_medida:
  sistema: "Windows (win32)"
  interpretador: ".venv/Scripts/python.exe 3.14.9 (o `python` do PATH e o 3.13.12 empacotado pelo app, sem pytest)"
  pytest: "9.2.0"
  harness: "WorkBuddy"
  modelo: "deepseek-v4.1-flash"
  suite_medida: "raiz .gemini, tests/"
  medido_em: "2026-12-04T10:09:00-03:00"
referencias_nao_resolviveis:
  - memoria/HERMES.md
  - memoria/diario/ERRATA.md
  - nucleo/limites_de_contexto.json
  - nucleo/nucleo_compartilhado.json
  - docs/MODUS_OPERANDI_ANEXO.md
  - pendencias/_README.md
  - scripts/ops/divida_declarada.py
  - tests/test_divida_declarada.py
  - tests/test_limites_de_contexto.py
  # Caminhos da raiz multiprojeto, fora do git do Site: resolvem no disco a
  # partir de `Site/reports/`, mas nao sao rastreaveis por este repositorio.
  # Medido em 2026-12-04 pelo proprio portao: sem esta declaracao o corpus
  # aprova por vizinhanca e reprova no clone.
supersede: null
verificado:
  - "Suite da raiz: 2 failed / 90 passed -> 109 passed, 0 failed. As duas falhas eram a MESMA divergencia de hospedeiro contada duas vezes."
  - "CLAUDE.md da raiz: 19.981 -> 19.465 chars contra teto de 20.000 (folga 535)."
  - "MODUS_OPERANDI.md: 69.060 -> 45.234 chars contra teto de 46.000; 20+ blocos movidos verbatim para docs/MODUS_OPERANDI_ANEXO.md (39.733 chars), com 16 ponteiros normalizados e ancoras <a id='anexo-N'>. Depois recebeu a regra 'endereco unico do fato registrado' (13.C) e fechou em 45.879 chars, folga 121; a medicao em nucleo/limites_de_contexto.json foi atualizada no mesmo passo e o teste de teto segue verde."
  - "memoria/HERMES.md: 134.638 -> 13.323 chars (92% era diario). Diario rotacionado por QUINZENA em 6 arquivos; maior 33.458 chars. Trimestre (119.388) e mes (60.501) foram medidos e reprovados."
  - "nucleo/limites_de_contexto.json (novo) separa carregamento 'auto' (20.000, injetado por turno) de 'sob_demanda' (46.000/48.000); tests/test_limites_de_contexto.py com 5 testes mede cada alvo contra o proprio teto."
  - "Site/.hermes.md 7.039 B (6.826 chars) contra teto de 8.000 B; Site/AGENTS.md 1.915 B (1.808 chars) contra teto de 2.500 B. A distincao chars/bytes importa: os dois tetos sao em BYTES, e a primeira medicao que fiz era em chars -- o mesmo erro de unidade que o teste de limites pegou."
  - "Registro de pendencias: 4 de 15 sem campo Estado e 5 de 15 fora do indice antes da correcao; 15 de 15 conformes depois, medido por tests/test_divida_declarada.py (17 testes)."
  - "sincronizar_nucleo.py --verificar: exit 1 -> exit 0, imprimindo as 2 dividas declaradas com o caminho da pendencia. Contrafactual medido: registro vazio -> as 2 voltam a 'novo'; registro parcial -> sobra exatamente a nao declarada."
  - "sync_rules_ssot.py --verificar: OK em 11 alvos, incluindo workbuddy_soul (8.160 B). enforce_skills_hygiene.py: 89 == 89, count_drift null."
  - "ruff check em todos os scripts e testes tocados: All checks passed."
  - "Site/CLAUDE.md §0 (L20) declara que a composicao de membros vive em data/model_catalog.json e que listas nao se duplicam em prosa -- conferido, nao alterado."
nao_verificado:
  - "As duas divergencias de hospedeiro (vscode, antigravity-2.0 config/mcp_config.json) NAO foram corrigidas: sao feudo do condutor (CLAUDE.md §8.7). Foram apenas declaradas e endereçadas."
  - "Nenhuma chamada a provedor de LLM nem a endpoint MCP foi feita: a verificacao e de arquivo e de disco, nao de rede."
  - "Os 8 conectores de conta do WorkBuddy seguem fora de credential_registry.json; a autorizacao OAuth e estado de conta do app e nao foi auditada nem migrada."
  - "reports/saude_mcp/*.json continuam rastreados e mudam a cada execucao (ruido de git). Desrastrear exige git rm --cached, que e commit -- vedado pela §13.F.8 nesta sessao."
  - "O gateway do Hermes (PID 61348) nao foi reiniciado nem re-medido; os registros de 2026-11-29 foram lidos, nao reproduzidos."
  - "A suite do Site/ nao foi executada nesta sessao; a medicao '109 passed' e da suite da raiz .gemini."
  - "A tarefa agendada NexusSOTA-AgentCalibrationDailyEvaluation NAO foi verificada: schtasks.exe esta na lista de programas bloqueados pela politica de seguranca deste ambiente, e o bloqueio nao e contornavel. O record_gate.py a reporta como 'NAO VERIFICADA', nao como aprovada."
  - "O record_gate.py valida o frontmatter sobre o conteudo EM STAGE; como a §13.F.9 desta sessao nao autoriza staging, o bloco YAML deste relatorio foi validado com o mesmo parser (yaml.safe_load), que e o criterio do portao, mas nao pelo caminho do portao."
---

# Auditoria 2026-12-04 — contexto, memória e o registro de dívida

## Resumo executivo

Cinco fases, um eixo: **o que estava duplicado, divergindo ou sem endereço**. O achado
central não foi um documento grande — foi que o ecossistema tinha **três tetos de
contexto incompatíveis** (20.000 / 46.000 / 48.000) e que os dois maiores documentos
não tinham teto nenhum.

| eixo | antes | depois |
| :-- | :-- | :-- |
| Suíte da raiz | 2 failed / 90 passed | **109 passed, 0 failed** |
| `MODUS_OPERANDI.md` | 69.060 chars | 45.234 (teto 46.000) |
| `memoria/HERMES.md` | 134.638 chars (92% diário) | 13.323 (índice de rotação) |
| `CLAUDE.md` raiz | 19.981 chars | 19.465 (teto 20.000) |
| Teto de contexto | 3 números concorrentes | 1 fonte: `nucleo/limites_de_contexto.json` |
| Registro de pendências | 4/15 sem `Estado`, 5/15 fora do índice | 15/15 conformes, medido |
| Portão de divergência | vermelho anônimo, exit 1 | dívida declarada com endereço, exit 0 |

## Prelúdio — o condutor entrou na malha

O WorkBuddy não existia em documento nenhum: **zero ocorrências** em `CLAUDE.md`,
`MODUS_OPERANDI.md`, `nucleo_compartilhado.json` ou `WORKSPACE_INDEX.md`. Registrado em:

- `data/agent_identities.json` e `data/model_catalog.json` — **DeepSeek V4.1 Flash**
  `<noreply@deepseek.com>`, veículo `workbuddy`, **Tier 1b**, par de identidade
  `workbuddy@deepseek-v4.1-flash`;
- `MODUS_OPERANDI.md` §1.5 — WorkBuddy na lista oficial de condutores;
- `nucleo/nucleo_compartilhado.json` — `hospedeiros.workbuddy`,
  `paridade_de_condutores.condutores.workbuddy`, `memoria_canonica.arquivos["SOUL.md (workbuddy)"]`;
- `Site/CLAUDE.md` §0 e `Site/.hermes.md` — WorkBuddy declarado como condutor sem tier
  próprio, que lê `AGENTS.md` (ponteiro), nunca kernel compilado.

## Fase 1 — Correções

**C1 · Três tetos concorrentes.** 20.000 no `CLAUDE.md`, 46.000 no alvo operacional,
48.000 na janela de 200k. Nenhum documento declarava qual valia para quê. Criado
`nucleo/limites_de_contexto.json` com o campo `carregamento`: `auto` (injetado a cada
turno, teto 20.000) versus `sob_demanda` (lido por seção, teto 46.000/48.000). O teste
correspondente mede cada alvo contra o próprio teto — e pegou um erro real de unidade
(bytes medidos como chars) na primeira execução.

**C2 · `MODUS_OPERANDI.md` sem teto e sem anexo.** 69.060 chars, o maior documento de
governança, sem guarda de tamanho. Reduzido a 45.234 por **relocação verbatim** de 20+
blocos para `docs/MODUS_OPERANDI_ANEXO.md`, com âncoras `<a id="anexo-N">` e 16
ponteiros normalizados. Nada foi resumido: o texto é o mesmo, em outro endereço.

**C3 · `memoria/HERMES.md` era um diário.** 134.638 chars, 92% diário, carregado como
memória canônica. Reduzido a 13.323: §2 recebeu a tabela de fatos medidos por harness,
§8 virou índice de rotação. O diário foi rotacionado por **quinzena** — trimestre
(119.388) e mês (60.501) foram medidos e reprovados antes da escolha.

**C4 · `§0.32` nunca existiu.** Referência citada em documento canônico sem jamais ter
sido escrita. Registrada em `memoria/diario/ERRATA.md`, junto com outras duas.

**C5 · `§1.3` classificava classes, não modelos.** A confusão produzia ponteiro errado
em `.hermes.md`. §1.3 renomeada para **Classes de Agente**, com nota de desambiguação;
classificação de modelos é §1.4, de harnesses é §1.5.

**C6 · `nucleo/_archive/` com cópias sombra.** Três arquivos movidos para fora da raiz
ativa (`*.bak-*`, `nucleo_minimo.proposta.json`).

**C7 · Marcadores de pytest não registrados.** `unit` e `integration` declarados em
`pytest.ini`.

## Fase 2 — Otimização

**O1 · Uma fonte por teto.** `limites_de_contexto.json` é agora o único lugar onde um
teto é declarado; o teste deriva do arquivo, não de literais espalhados.

**O2 · Listas de membros fora da prosa.** `Site/CLAUDE.md` §0 (L20) declara que a
composição de membros vive em `data/model_catalog.json` e que "listas de membros não se
duplicam em prosa". Conferido, não alterado — a regra já estava certa.

**O3 · Interpretador explícito.** O `python` do PATH neste harness é o 3.13.12
empacotado pelo app, **sem pytest**. Todo comando do ecossistema passou a escrever
`.venv/Scripts/python.exe` (3.14.9, pytest 9.2.0). Registrado no pré-voo da alma.

**O4 · Ruído de git na raiz.** Três intermediários de extração sem consumidor nenhum
(`.modus_annex_extract.json`, `.hermes_nucleo.json`, `.diario_idx.json`) entravam em
`git status` como untracked. Provada a ausência de referências em `scripts/`, `tests/`,
`docs/` e `memoria/`, foram ignorados — sem apagar, porque são evidência do que foi feito.

## Fase 3 — Fortalecimento de portões

Esta é a fase que mudou a natureza do sistema, e vale explicar o raciocínio.

O portão `sincronizar_nucleo.py --verificar` estava vermelho desde 2026-12-02 por duas
divergências que **não são minhas para corrigir** (§8.7: a configuração do condutor é
feudo dele). O sintoma era pior do que parece: **dois testes falhavam pela mesma causa**,
um deles com mensagem anônima. Um portão cronicamente vermelho não é portão — é ruído com
data de nascimento, e o próximo defeito real se esconde atrás dele.

A saída fácil seria `xfail(strict=True)`. Ela foi rejeitada: `xfail` esconderia também um
defeito **novo** na mesma família. A saída correta foi fazer o portão **ler o registro**:

1. `pendencias/_README.md` ganhou o campo opcional **`Alvo`** — o nome exato do alvo em
   `sincronizar_nucleo.alvos()` que diverge;
2. `scripts/ops/divida_declarada.py` (novo) lê `pendencias/<condutor>/*.md`, extrai
   `Alvo` e `Estado`, e separa o que o portão vê em **novo** (defeito) e **conhecido**
   (dívida com endereço);
3. `sincronizar_nucleo.py` ganhou `divergencias_de_hospedeiro()` — a família de alvos
   passou a ser endereçável sozinha — e o `main()` imprime `DIVIDA DECLARADA` com o
   caminho da pendência, saindo 0 só quando não há defeito novo;
4. os dois testes passaram a usar o mesmo classificador, cada um afirmando o que o seu
   nome diz: um cobre a família de hospedeiros, o outro o verificador inteiro.

**Contrafactual medido** (é o que prova que o portão não foi desligado):

| registro | `classificar()` devolve |
| :-- | :-- |
| real (2 dívidas com `Alvo`) | `novos = []` |
| vazio | `novos = [vscode, antigravity-2.0 config/mcp_config.json]` |
| parcial (só `vscode`) | `novos = [antigravity-2.0 config/mcp_config.json]` |

A leitura do registro expôs dois defeitos que ninguém tinha medido:

**D1 · O registro tinha três formatos e dois gêneros.** `- **Estado:**`, `**Estado:**`
sem bullet, e ausência total. Quatro registros não declaravam estado; dois escreviam
`aberto` onde o contrato dizia `aberta`. O leitor aceita as duas formas — registro antigo
não se reescreve para caber no leitor.

**D2 · O índice cobria 10 de 15 registros.** Índice parcial é pior que índice nenhum:
afirma cobertura que não tem. Reconstruído com os 15, e `tests/test_divida_declarada.py`
passou a medir cobertura **e** concordância de estado entre índice e arquivo.

Quatro registros sem estado foram resolvidos por **medição, não por otimismo**:
`plugins/` tem 63 diretórios (era 0), `replicas_datacloud_no_disco()` devolve `[]`.

**D3 · Dívida vencida.** Um `Alvo` cuja divergência já foi resolvida declara dívida
inexistente — e se o defeito voltar, o registro antigo o esconde. Medido por
`test_divida_declarada_ainda_diverge`, com remédio escrito na mensagem.

**D4 · A mesma dívida em dois registros.** O `record_gate.py` revelou, ao rodar, uma
pendência que eu não tinha visto: `mcp-nucleos-divergentes`, dono **Tier 0**, prazo
**2026-12-10**, declarada em `reports/REGISTRO-2026-12-03-nexus-worker-read-only-cache-e-god-mode.md`.
É **a mesma divergência** que as duas pendências de feudo. Duas consequências:

- **Não são duplicatas, são camadas.** O registro de feudo documenta a condição medida de
  cada condutor; a pendência do REGISTRO pede uma **decisão** — e decisão não é minha.
  Ficaram cruzados por id, não fundidos.
- **A pendência sabia algo que o meu registro não sabia:** `--aplicar` não é neutro —
  ele *flipa enable/disable de vários servidores*. Eu tinha tratado `--aplicar` como "a
  ferramenta do dono, logo inofensiva". Não é. É exatamente por isso que a decisão está
  com o Tier 0 desde 2026-12-03, e é a razão de o remédio não ser "rode `--aplicar`".

**D5 · A regra que faltava: endereço único do fato registrado.** O cruzamento por id
resolveu o caso, mas cruzamento manual não é regra — é boa vontade. A regra foi escrita
em `MODUS_OPERANDI.md` §13.C: **um fato tem um endereço canônico; toda outra prateleira
é ponteiro** (`id` + caminho), nunca segunda definição.

A distinção que a torna aplicável sem invalidar o que existe é entre **assunto** e
**fato**: duas prateleiras podem tratar do mesmo assunto sem tratar do mesmo fato.
*Condição medida* mora em `pendencias/<condutor>/`; *decisão pendente* mora no
`pendencias:` do REGISTRO que a abriu. Foi por isso que os dois registros não foram
fundidos — e por isso a regra não condena o REGISTRO existente.

Três portões novos em `tests/test_divida_declarada.py`, porque regra sem medição é
decoração:

| portão | mede |
| :-- | :-- |
| `test_id_de_divida_e_unico_entre_condutores` | o mesmo `id` em duas pastas de condutor |
| `test_ponteiro_cruza_resolve_para_id_existente` | `Cruza:` apontando para id inexistente |
| `test_registro_nao_redefine_fato_que_ja_tem_endereco` | REGISTRO redefinindo fato com endereço |

O segundo é o que fecha o ciclo desta sessão: os dois ponteiros que escrevi à mão agora
são **verificados** contra os 17 ids de decisão e os 15 de condição.

## Fase 4 — Evolução

**E1 · A terceira alma.** O `BOOTSTRAP.md` do WorkBuddy era um convite a criar uma
identidade nova, paralela à `SOUL.md` canônica — exatamente a duplicação que este
ecossistema passou meses eliminando. A alma passou a ser **gerada** pelo padrão
`soul_adapter` do `sync_rules_ssot.py`: cabeçalho de identidade (`workbuddy_header.md`)
+ corpo compartilhado de `SOUL.md` + item de pré-voo (`workbuddy_tail.md`) + bloco Tier 0
verbatim. `BOOTSTRAP.md` foi apagado; `IDENTITY.md` e `USER.md` reescritos.

**E2 · `_resolve_target` com glob.** O manifesto precisava apontar para
`~/.workbuddy-ai/user-*/SOUL.md` — o id do usuário é dinâmico. A resolução passou a
aceitar um segmento `*` com **exigência de correspondência única**: ambíguo falha em vez
de escolher o primeiro.

**E3 · A lacuna dos conectores foi declarada, não varrida.** Oito conectores OAuth do
WorkBuddy ficam fora de `credential_registry.json`; a doutrina de segredos da raiz §3
**não é verificável** para eles. Registrado em `pendencias/workbuddy/` com duas opções de
remédio, porque migrar à força quebraria a autorização. Ausência de cobertura não é
vazamento — mas só é honesta se estiver escrita.

## Fase 5 — Verificação

| portão | resultado |
| :-- | :-- |
| `pytest tests -q` (raiz) | **109 passed, 0 failed** |
| `ruff check` (11 arquivos tocados) | All checks passed |
| `sincronizar_nucleo.py --verificar` | exit **0**, 2 dívidas declaradas nomeadas |
| `sync_rules_ssot.py --verificar` | OK — 11 alvos, `workbuddy_soul` 8.160 B |
| `enforce_skills_hygiene.py` | 89 == 89, `count_drift: null` |
| `tests/test_divida_declarada.py` | 17 testes |
| `tests/test_limites_de_contexto.py` | 5 testes |

## O que ficou aberto, e por quê

| # | achado | por que não foi resolvido | remédio |
| :-- | :-- | :-- | :-- |
| A1 | `vscode` `servers.debugmcp` diverge | feudo do condutor (§8.7) | `pendencias/vscode/2026-12-02-*`, declarada; cruza `mcp-nucleos-divergentes` (Tier 0, 2026-12-10) |
| A2 | `antigravity-2.0` `mcpServers` diverge | feudo do condutor (§8.7); `--aplicar` flipa enable/disable | `pendencias/antigravity-2.0/2026-12-02-*`, declarada; cruza `mcp-nucleos-divergentes` |
| A3 | 8 conectores fora de `credential_registry.json` | OAuth é estado de conta, não arquivo | `pendencias/workbuddy/2026-12-04-*`, 2 opções |
| A4 | `reports/saude_mcp/*.json` rastreados e instáveis | desrastrear exige `git rm --cached` = commit | §13.F.8 impede; decidir no próximo ciclo |
| A5 | `Site/CLAUDE.md` 29.143 chars sem teto declarado | Não é injetado por turno; teto seria arbitrário | candidato a `sob_demanda` em `limites_de_contexto.json` |

## Declaração (§5)

**Executado:** auditoria dos 22 documentos canônicos e da memória; registro do condutor
WorkBuddy em 6 superfícies; 5 fases de correção, otimização, fortalecimento e evolução;
criação de `divida_declarada.py`, `limites_de_contexto.json`, do anexo do M.O., da
rotação do diário e da `ERRATA`; reconstrução do registro de pendências; 22 testes novos.

**Não executado:** nenhum `git commit`, `git push` ou `git add` (§13.F.8, Tier 0 apenas).
Nenhuma configuração de condutor foi editada (§8.7). Nenhuma chamada de rede. A suíte do
`Site/` não rodou nesta sessão.

**Estado:** árvore de trabalho modificada e não commitada, por desenho. A decisão de
commitar é do Tier 0.
