---
name: sota-engineering-lifecycle
description: >-
  Ciclo de engenharia SOTA de ponta a ponta: fases táticas (/think, /nano, build
  sob Target Lock, /review, /qa, /security, /ship, /guard), portão de cinco fases
  interpretado com honestidade de medição e invariantes multi-agente. Use antes de
  commit, release, auditoria estrutural ou sempre que precisar decidir entre
  medir, declarar indisponível ou bloquear.
metadata:
  hermes:
    tags: ["lifecycle", "quality-gate", "target-lock", "sota", "governanca"]
    category: devops
    related_skills:
      [
        "sota-quality-gate",
        "sota-tactical-orchestrator-nanostack",
        "verification-before-completion",
        "site-session-handoff",
      ]
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

# SOTA Engineering Lifecycle

Fusão de `sota-tactical-orchestrator-nanostack`, `sota-quality-gate` e da
disciplina de escopo/tokens do kernel, sem repetir o que o kernel já impõe
nativamente (Target Lock global, regras de credencial, concorrência). Aqui
ficam só as regras operacionais que um executor precisa consultar.

## 1. Quando usar

- Antes de commit, release ou auditoria de qualidade.
- Ao fatiar uma tarefa grande em fases verificáveis.
- Quando não está claro se uma verificação foi medida, referenciada ou
  simplesmente não rodou.

## 2. Fases e critério de aceite

| Fase        | Objetivo               | Aceite (medido, não declarado)                             |
| :---------- | :--------------------- | :--------------------------------------------------------- |
| `/think`    | validar premissas      | hipótese alternativa descartada com evidência ou declarada |
| `/nano`     | plano de escopo        | DAG + lista explícita de arquivos autorizados              |
| Build       | editar sob Target Lock | só as linhas do delta; interfaces públicas intactas        |
| `/review`   | auditoria de drift     | diff conferido linha a linha contra o plano                |
| `/qa`       | verificação empírica   | saída real de teste, com contagem da execução atual        |
| `/security` | blindagem              | segredo/injeção/CORS verificados no artefato               |
| `/ship`     | release                | portão de cinco fases (§3) verde ou lacuna declarada       |
| `/guard`    | trava                  | comando destrutivo recusado antes de executar              |

Regra de ouro: uma fase que não produziu artefato observável é `NAO MEDIDA`,
nunca aprovada por valores de referência.

## 3. Portão de cinco fases (`scripts/ops/cwv_gate.ps1`)

| #   | Fase                   | Critério                                                                                         |
| :-- | :--------------------- | :----------------------------------------------------------------------------------------------- |
| 1   | Core Web Vitals        | LCP ≤ 2,5 s, CLS ≤ 0,1, INP ≤ 200 ms, TTFB ≤ 800 ms — só com medição real                        |
| 2   | Acessibilidade         | zero violações nas regras efetivamente executadas; análise estática ≠ auditoria WCAG em execução |
| 3   | CVE                    | zero em `npm audit`; conformidade no `uv.lock`                                                   |
| 4   | SRI & integridade      | hashes SHA-512 válidos para scripts e fontes externas                                            |
| 5   | Higiene de repositório | zero blob > 5 MB fora do LFS; `.ps1` UTF-8 sem BOM                                               |

Execução:

1. Congele o hash e registre alterações não commitadas antes de rodar.
2. `npm run sota:full`; se falhar cedo, rode as superfícies restantes
   separadamente e marque o portão integrado como reprovado.
3. `npm test`, `npm audit --audit-level=low`, `npm run lint:workflows`,
   `npm run python:test` sem inventar flags no nível do npm.
4. `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/ops/cwv_gate.ps1`.
5. Registre as contagens da execução atual; nunca fixe número de testes.

O portão não autoriza bypass, commit, push, correção automática nem alegação de
CWV/A11y real sem instrumentação observável. Vulnerabilidade sem correção
upstream permanece visível com exposição e mitigação documentadas.

## 4. Disciplina de escopo e tokens

- **Imutabilidade fora do delta:** variáveis, imports, tipos e estilos
  adjacentes intocados; sem "Boy Scout rule".
- **Formato SEARCH/REPLACE** com contexto mínimo; diffs de 120–150 linhas.
- **Contratos preservados:** assinaturas, retornos, nomes públicos e interfaces
  fora do escopo não mudam; sem dependência nova sem instrução.
- **Tipagem estrita:** Zod (`z.infer`) no frontend; Pydantic v2 / PEP 585+604 no
  backend; zero `Any` onde há tipo real.
- **Densidade Shannon:** sem preâmbulo, filler, repetição de input ou resumo
  redundante; cada frase carrega fato verificável ou regra.
- **Execução silenciosa:** logs brutos de build/teste ficam fora do chat; só o
  resultado e a evidência entram.
- **Higiene de saída:** `.ps1` em ASCII puro; KaTeX com `\$`; Mermaid com
  cabeçalho homologado (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`).

## 5. Invariantes multi-agente e segurança

1. **Separação de papéis:** `Autor != Revisor de aceite != Revisor de código`;
   revisores e validadores são read-only e não executam `git commit/push/checkout`.
2. **Auditoria pré-instalação:** skill/plugin de terceiro passa por
   `skillspector scan <path>`; `CRITICAL`/`HIGH` (`SKILL-*`, `EXEC-*`, `SUP-*`)
   bloqueiam a promoção.
3. **Cercas e lacunas:** distinguir `HARNESS_GAP` (CLI ausente, porta offline)
   de `CODE_DEFECT`; nunca apagar um com o nome do outro.
4. **Leis algébricas PMev:** funções críticas preservam $\sum p_i = 1$,
   monotonicidade de stack e equivalência Python ↔ Rust/WASM.

## 6. Pitfalls medidos

- `ruff format --check` roda no pre-commit: formate antes.
- O hook do pre-commit executa a suíte inteira (300+ s): `--no-verify` só com o
  portão de cinco fases já verde e testes conhecidos verdes.
- O pre-push repete a suíte: mesma condição.
- O `pwsh` pode ser bloqueado pelo harness: operações equivalentes podem ser
  executadas no shell PowerShell da sessão.

## 7. Declaração final (obrigatória)

Liste: verificações que rodaram com resultado, verificações que não rodaram com
o motivo, e o que depende de decisão do Tier 0. Verificação não executada não é
verificação aprovada.
