---
id: registro-2026-11-09-elevacao-dependencias-e-fork-eigen
tipo: registro
escopo: Site -- elevacao dependencias regex 2026.11.9, ai 7.0.166, lastro diario e fork eigen spbench
ecossistema: nexus-sota
autor: Gemini 3.8 Flash <noreply@google.com>
criado_em: '2026-11-09T00:48:00-03:00'
atualizado_em: '2026-11-09T00:48:00-03:00'
commit: HEAD
classes:
  - interno
  - medido
  - governanca
  - registro
  - dependencias
  - backend
verificado:
  - 'Elevacao de regex para >=2026.11.9 no pyproject.toml e requirements.txt'
  - 'Elevacao de ai para ^7.0.166 no package.json e package-lock.json'
  - 'Criacao e envio do fork eigen (https://github.com/RaphaelVitoi/eigen.git) com branch fix/spbench-dtd-pcdata'
  - 'Geracao do lastro diario de calibracao em reports/agent-calibration/daily/2026-11-09.json'
  - 'Execucao dos testes e portao de integridade SOTA aprovados'
nao_verificado:
  - 'Execucao em producao conteinerizada sob Cloud Run / Docker'
config_medida:
  congelada_em: '2026-11-09'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: '2026-11-09'
  toolchain: uv lock + npm install + record_gate.py
  python: 3.14.9
  so: Windows
caminhos:
  - .gitmodules
  - core/vendor/eigen
  - package-lock.json
  - package.json
  - pyproject.toml
  - reports/agent-calibration/daily/2026-11-09.json
  - reports/REGISTRO-2026-11-09-elevacao-dependencias-e-fork-eigen.md
  - requirements.txt
  - uv.lock


---

# Registro: Elevacao de Dependencias e Integracao Fork Eigen

## 1. Contexto e Motivacao

1. **Dependencias Python & Node:** Atualizacao cirurgica de 
egex>=2026.11.9 e i@^7.0.166.
2. **Saude da Malha:** Criacao do lastro diario deterministico de calibracao em 
eports/agent-calibration/daily/2026-11-09.json.
3. **Submodulo Eigen & Spbench:** Publicacao do fork RaphaelVitoi/eigen no GitHub com a correcao de validacao DTD de ench/spbench/spbench.dtd (#PCDATA), ancorando o submodulo no fork oficial.

## 2. Acoes Executadas

- Elevacao de pacotes e sincronizacao de lockfiles (uv.lock e package-lock.json).
- Adicao e push remoto do fork https://github.com/RaphaelVitoi/eigen.git na branch ix/spbench-dtd-pcdata.
- Reconciliacao formal de 58 ancoras historicas conforme M.O. 13.F.
