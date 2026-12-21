---
id: registro-2026-12-05-envelope-markdownlint-e-caminhos-skills-library
tipo: registro
escopo: 'Envelope dos seis CONTEXT.md de skills_library/domains: MD022/MD032 zerados
  e 23 caminhos relativos mortos corrigidos (17 skills + 6 cookbooks), sem alteracao
  de conteudo roteavel'
ecossistema: nexus-sota
autor: DeepSeek V4.1 Flash <noreply@deepseek.com>
criado_em: '2026-12-05T09:45:30-03:00'
atualizado_em: '2026-12-05T09:45:30-03:00'
commit: HEAD
classes:
- interno
- registro
- governanca
- skills
- qualidade
caminhos:
- skills_library/domains/01-pmev-and-quant/CONTEXT.md
- skills_library/domains/02-engineering-and-quality/CONTEXT.md
- skills_library/domains/03-runtime-and-credentials/CONTEXT.md
- skills_library/domains/04-browser-and-ui-design/CONTEXT.md
- skills_library/domains/05-data-and-knowledge/CONTEXT.md
- skills_library/domains/07-governance-and-handoff/CONTEXT.md
- reports/REGISTRO-2026-12-05-envelope-markdownlint-e-caminhos-skills-library.md
verificado:
- markdownlint em skills_library com a configuracao do repositorio passou de 48 erros
  MD022/MD032 para 0 erro e 0 aviso nos seis arquivos
- diff do envelope de lint medido em 24 insercoes e 0 delecoes, todas linha em branco,
  nenhuma linha de conteudo reescrita
- os 23 caminhos relativos resolvem contra o diretorio do proprio arquivo depois da
  correcao; antes da correcao os 23 estavam mortos sob qualquer base unica de resolucao
- 'integridade do indice conferida por script -- 6 context_path e 6 default_cookbook
  do index.json existem, 17 SKILL.md em .agents/skills e 6 cookbooks em disco,
  numeros identicos aos declarados no cabecalho do indice mestre'
- contagem declarada em cada titulo Canonical Skills igual a contagem real de itens
  listados nos seis arquivos
nao_verificado:
- consumo dos caminhos por resolvedor automatico externo ao repositorio; a verificacao
  foi por resolucao direta contra o sistema de arquivos, nao por execucao de um loader
- comportamento dos cookbooks em execucao, fora do escopo deste envelope
---

# Envelope de lint e integridade referencial da skills_library

## Achado que originou o envelope

O diagnostico do editor apontou MD022/MD032 em tres dos seis `CONTEXT.md` de dominio. A medicao no repositorio mostrou que o conjunto era maior: os **seis** arquivos tinham o mesmo defeito, 48 erros no total, e o recorte colado estava truncado. Corrigir tres deixaria o portao de lint vermelho em tres arquivos identicos -- verde falso por recorte, nao por conserto.

## Segundo achado, nao presente no diagnostico

Os mesmos seis arquivos citavam 23 caminhos relativos que nao resolviam:

| Classe | Forma antiga | Resolvia para | Forma corrigida |
| :--- | :--- | :--- | :--- |
| 17 skills | `../../.agents/skills/<nome>/SKILL.md` | `skills_library/.agents/...` (inexistente) | `../../../.agents/skills/<nome>/SKILL.md` |
| 6 cookbooks | `cookbooks/<nome>.yaml` | `skills_library/domains/<dominio>/cookbooks/...` (inexistente) | `../../cookbooks/<nome>.yaml` |

Nao havia base unica de resolucao capaz de salvar os dois grupos ao mesmo tempo: relativo ao diretorio do arquivo os cookbooks quebravam, relativo a raiz da biblioteca as skills quebravam. Um documento cuja funcao e rotear carga de skill com caminho morto nao roteia nada.

## O que mudou

1. Linhas em branco depois de cada titulo e ao redor de cada lista, aplicadas pelo fixer canonico do repositorio, nao por script proprio.
2. Prefixo relativo dos 23 caminhos, corrigido para resolver contra o diretorio do arquivo.

Nenhuma frase, nenhum titulo, nenhuma skill, nenhum cookbook e nenhuma contagem foram alterados.

## Reconciliacao de ancoras

Dois registros historicos declaram esses seis arquivos como ancora: o registro de 2026-11-22 (ICM rules SSOT) e o handoff de 2026-12-01 (poda de skills). Nenhum dos dois perdeu validade, e por isso a reconciliacao vem como `revisoes_de_ancora` neste registro central, e nao como reescrita dos documentos historicos.
