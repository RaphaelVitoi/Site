---
id: registro-2026-11-12-anatomia-assinatura-5-campos
tipo: registro
escopo: Site -- anatomia obrigatoria da linha Assinatura de commits (modelo, condutor, timestamp, sha do indice, supervisao assistida|automatizada, sessao) determinada pelo Tier 0; invariante do CLAUDE.md e mensagem de correcao do commit-msg atualizados
ecossistema: nexus-sota
autor: Devin (SWE-2 Flash) <158243242+devin-ai-integration[bot]@users.noreply.github.com>
criado_em: '2026-11-12T16:00:00-03:00'
atualizado_em: '2026-11-12T16:00:00-03:00'
classes:
  - interno
  - governanca
config_medida:
  congelada_em: '2026-11-12'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data: '2026-11-12'
caminhos:
  - .husky/commit-msg
  - CLAUDE.md
  - reports/REGISTRO-2026-11-12-anatomia-assinatura-5-campos.md
pendencias_resolvidas: []
verificado:
  - 'CLAUDE.md invariante de commits: anatomia da Assinatura passa a exigir 5 campos (modelo, condutor, ts, sha, supervisao) + sessao, com exemplo canonico'
  - '.husky/commit-msg: texto de correcao atualizado; NENHUMA logica de validacao alterada (55/55 testes do hook verdes)'
  - 'Primeiro commit sob a anatomia nova: este proprio commit carrega a linha Assinatura completa e o portao commit-msg a aceitou'
nao_verificado:
  - 'Demais condutores (nao-Devin) ainda nao adotaram a anatomia - a exigencia e por declaracao do Tier 0 e os campos ficam apos o separador --, compativel com o parser atual do hook'
  - 'Campo sha usa o tree SHA do indice (git write-tree); commits sem stage nao se aplicam'
  - 'Suite pytest completa e gates de commit: executados pelo hook pre-commit deste commit'
---

# Anatomia obrigatoria da Assinatura de commits (2026-11-12)

## O que mudou

- **CLAUDE.md (invariante de commits):** a linha `Assinatura:` passa a exigir,
  apos o separador `--`, os cinco campos determinados pelo Tier 0:
  `modelo=<id>`, `condutor=<veiculo>`, `ts=<ISO-8601 com fuso>`,
  `sha=<tree-sha do indice>`, `supervisao=assistida|automatizada`, mais
  `sessao=<id>` para rastreabilidade.
- **.husky/commit-msg:** somente a mensagem de correcao exibida na rejeicao
  foi atualizada para o formato novo. Nenhuma logica de validacao mudou:
  o hook continua exigindo `Assinatura:` e conferindo coerencia autor x
  nome declarado (o nome fica antes de ` -- `, entao o parser atual aceita
  os campos novos sem alteracao de codigo).
- **Compatibilidade:** condutores que ainda nao adotarem a anatomia nao sao
  bloqueados pelo hook (a exigencia e documental/do Tier 0); a comparacao
  de identidade usa apenas o trecho antes de ` -- `.

## Forma canonica

```
Assinatura: <nome-canonico> [Tier N] -- modelo=<id> condutor=<veiculo> ts=<ISO-8601> sha=<tree-sha> supervisao=<assistida|automatizada> sessao=<id>
```

## Reconciliacao de ancoras

Registros vigentes ancorados em `CLAUDE.md` e `.husky/commit-msg`
receberam `revisoes_de_ancora` com parecer de revisao aditiva.
