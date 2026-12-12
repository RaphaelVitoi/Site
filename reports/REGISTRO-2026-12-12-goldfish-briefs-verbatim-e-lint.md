---
id: registro-2026-12-12-goldfish-briefs-verbatim-e-lint
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-12T06:45:07-03:00
commit: 6804387e
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - ".claude/goldfish/modus-operandi-codebase.md"
  - ".claude/goldfish/modus-operandi-structural.md"
  - ".claude/goldfish/modus-operandi-style.md"
  - ".claude/goldfish/site-claude-codebase.md"
  - ".claude/goldfish/site-claude-structural.md"
  - ".claude/goldfish/site-claude-style.md"
  - ".claude/goldfish/raiz-claude-codebase.md"
  - ".claude/goldfish/raiz-claude-structural.md"
  - ".claude/goldfish/raiz-claude-style.md"
verificado:
  - "drift verbatim medido antes da regeneracao (linhas nao-vazias, embebido vs
    fonte): site-claude 178 vs 180 (updated_at 2026-12-02 vs 2026-12-05),
    raiz-claude 147 vs 117, modus-operandi 410 vs 221 (fonte atual enxuta com
    nota de teto/rotacao de 2026-12-05)"
  - "regeneracao: secao DOCUMENTO ALVO dos 9 briefs substituida pelo conteudo
    atual das fontes (Site/CLAUDE.md, ~/.gemini/CLAUDE.md,
    ~/.gemini/MODUS_OPERANDI.md), wrapper de cada brief preservado; passe
    fence-aware de lint aplicado em seguida (site: 28 marcadores + 2 blanks de
    frontmatter; raiz: 19 marcadores; modus: 97 marcadores)"
  - "markdownlint nos 9 briefs: exit 0; fontes Site/CLAUDE.md e raiz CLAUDE.md:
    exit 0; MODUS_OPERANDI.md da raiz com MD049 saneado (emphasis *explicit
    caching* -> _explicit caching_) e reancorado em
    nucleo/limites_de_contexto.json (41285 -> 40874 medido), teste de tetos da
    raiz 6/6 verde"
  - "verbatim pos-regeneracao conferido por script: texto normalizado (blancos e
    marcadores de lista) identico a fonte nos 9 (180/117/221 linhas) e fences
    crus identicos (3/1/0 por familia)"
  - "manifest.json reverificado: JSON valido, 9 entradas consistentes (arquivo
    existe, lente/agente/persona/descricao conferem 9/9);
    goldfish_review_report.md fora do manifesto por desenho (relatorio
    consolidado, nao brief) e lint limpo como esta"
nao_verificado:
  - "regeneracao feita por script ad-hoc em TEMP do harness (nao versionado):
    proxima sincronizacao verbatim+lint exige recriar o procedimento"
  - "diagnosticos de IDE ate re-scan pos-pull; CI pos-push em watch"
revisoes_de_ancora:
  - registro: "registro-2026-12-12-laya-060-migracao-e-saneamento-lint"
    caminhos:
      - ".claude/goldfish/modus-operandi-codebase.md"
    parecer:
      "Revisado contra o diff: o brief codebase e regenerado com o verbatim
      atual do MODUS_OPERANDI.md (documento enxuto pos-rotacao de 2026-12-05) e
      segue lint zero; as afirmacoes factuais do registro anterior (migracao
      laya 0.6.0, S3776, medicoes) nao dependem do conteudo embutido do brief e
      permanecem validas."
---

# Briefs Goldfish — verbatim regenerado + lint zero (2026-12-12)

Registro central do commit documental que regenera a secao
`DOCUMENTO ALVO (verbatim)` dos 9 briefs Goldfish (3 lentes x 3 documentos) a
partir das fontes atuais e os mantem com markdownlint zero. Apos a regeneracao,
o commit companheiro no repo raiz saneia o MD049 restante na fonte
`MODUS_OPERANDI.md` e reancora seu teto medido.

## O que mudou

- `modus-operandi-*.md`: o documento embutido passa do MO integral antigo (410
  linhas nao-vazias) para o MO atual pos-rotacao (221), incluindo a nota de teto
  e rotacao de 2026-12-05.
- `site-claude-*.md`: embutido atualizado ao `Site/CLAUDE.md` vigente
  (`updated_at` 2026-12-05, 180 linhas nao-vazias).
- `raiz-claude-*.md`: embutido atualizado ao `~/.gemini/CLAUDE.md` vigente (117
  linhas nao-vazias).
- Passe fence-aware pos-regeneracao em todos: marcadores de lista das fontes
  convertidos para `*` (consistencia com o primeiro item de cada brief) e blanks
  ao redor dos `---` de frontmatter; fences preservados crus.

## Verificacao

- `markdownlint` exit 0 nos 9 briefs e nas fontes `Site/CLAUDE.md` e
  `~/.gemini/CLAUDE.md`; `~/.gemini/MODUS_OPERANDI.md` limpo apos o saneamento
  MD049 no commit companheiro da raiz.
- Comparacao normalizada embebido-vs-fonte identica nos 9 (texto e fences).
- `manifest.json` reverificado sem divergencias (ver campo `verificado`).
