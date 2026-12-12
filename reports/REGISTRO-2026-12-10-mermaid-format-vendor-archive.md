---
id: registro-2026-12-10-mermaid-format-vendor-archive
tipo: registro
escopo: Site
ecossistema: gemini-antigravity
autor: tinsel-alpha-free
criado_em: 2026-12-10T05:19:06-03:00
commit: 22fc19af
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-10
verificado:
  - "10 diagnosticos mermaid-format (linhas 498-507) zerados na causa: linhas do
    bloco gitGraph re-indentadas para lead=0 no README vendor chromium-bidi
    (medido: 10/10 lead=0)"
  - "bloco gitGraph revalidado por mermaid.parse apos dedent + trim do espaco
    final no id v0.5.1 (diagramType=gitGraph, exit 0)"
  - ".prettierignore inclui .agents/skills_archive/; prettier --check no README
    vendor confirma exclusao (No matching files)"
  - "arquivo vendor e gitignored (.gitignore:264): formatacao local nao
    versionavel; a mudanca versionavel e a prevencao de escopo"
nao_verificado:
  - "re-diagnostico ao vivo da extensao mermaid-format no IDE do host (extensao
    fora de ~/.vscode/extensions; medicao depende da proxima abertura apos
    reload)"
  - "CI remoto do push"
revisoes_de_ancora:
  - registro: "registro-2026-09-13-otimizacoes-helpers-antientropia-e-feedback"
    caminhos:
      - ".prettierignore"
    parecer:
      ".agents/skills_archive/ adicionado ao .prettierignore espelhando
      .gitignore:264 e .markdownlintignore:51-52; protecoes existentes
      (.pytest_cache/, .ruff_cache/, AGENTS.md, CLAUDE.md) preservadas intactas."
---

# REGISTRO — Diagnósticos mermaid-format em vendor arquivado (chromium-bidi)

O IDE reportou 10 linhas `unformatted` (owner `mermaid-format`, source
`Mermaid Viewer`) nas linhas 498–507 do
`.agents/skills_archive/stitch_vendor_20261122/stitch-extract-static-html/node_modules/chromium-bidi/README.md`.
Causa medida: as 10 linhas do bloco `gitGraph` tinham 7 espaços de indentação (a
linha `gitGraph`, lead=0, não foi diagnosticada). O arquivo é vendor de terceiro
em archive gitignored (`.gitignore:264`), já excluído em
`.markdownlintignore:51-52`, mas **não** em `.prettierignore` — e a extensão
`mermaid-format` não respeita nenhum dos dois. Correção em duas camadas: (1)
dedent das 10 linhas + trim do espaço final dentro do id `"release: v0.5.1 "` no
próprio arquivo (local, não versionável — zera o diagnóstico agora); (2)
`.agents/skills_archive/` adicionado ao `.prettierignore` (versionável — o
formatador do repo nunca mais toca o archive de ~102 MB, espelhando `.gitignore`
e `.markdownlintignore`). Não se tocou `.vscode/settings.json`: mecanismo não
provado para esta extensão e custo de âncoras desproporcional.

Evidência (comandos literais desta rodada):

```text
medicao lead linhas 496-508 (antes)   -> 498-507 lead=7 (diagnosticadas), 497 lead=0
medicao lead linhas 496-508 (depois)  -> 10/10 diagnosticadas com lead=0, APROVADO
node validate_mermaid_parse2.mjs     -> mermaid.parse: { diagramType: 'gitGraph' }, EXIT 0
npx prettier --check --ignore-path .prettierignore <README vendor>
                                     -> [error] No matching files (ignorado), EXIT 2 esperado
git check-ignore -v <README vendor>  -> .gitignore:264:.agents/skills_archive/
git ls-files <README vendor>         -> vazio (nao versionado)
```
