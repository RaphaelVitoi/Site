---
id: registro-2026-12-02-isolamento-chroma-no-xdist
tipo: registro
escopo: "Site -- isolamento do ChromaDB no pytest-xdist: os tres arquivos que instanciam MemoryRAG passam a compartilhar o grupo rag-chroma, porque workers paralelos disputavam a migracao do mesmo .chroma_db e o start() falhava de forma intermitente"
autor: "DeepSeek V4.1 Flash Free <noreply@deepseek.com>"
criado_em: "2026-12-02T09:54:00-03:00"
commit: HEAD
classes:
  - interno
  - engenharia
  - testes
  - ci
caminhos:
  - tests/test_chunking_rag.py
  - tests/test_ingestao_superseded.py
  - tests/test_lancedb_chroma_dual_rag.py
verificado:
  - "O job Python 3.12 do run 46882877981 passou na tentativa 1 e falhou na tentativa 2 em test_memory_rag_dual_engine_routing com AttributeError: 'RustBindingsAPI' object has no attribute 'bindings'."
  - "Traceback completo: MemoryRAG.__init__ -> chromadb.PersistentClient -> RustBindingsAPI.stop() -> del self.bindings. O stop() de limpeza mascara a falha original do start() quando dois processos abrem o mesmo .chroma_db."
  - "Apenas tests/test_chunking_rag.py, tests/test_ingestao_superseded.py e tests/test_lancedb_chroma_dual_rag.py instanciam MemoryRAG(); os tres usavam o caminho padrao .claude/agent-memory/.chroma_db."
  - "pytest dos tres arquivos com -n 3 --dist loadfile: 28 passed, zero erros e zero warnings."
  - "ruff check e ruff format --check nos tres arquivos: All checks passed, 3 files already formatted."
  - "O padrao xdist_group ja era usado em tests/test_llm_ollama_integracao_real.py para concentrar o daemon Ollama num unico worker."
nao_verificado:
  - "A corrida em si nao foi forcada localmente; o grupo elimina a concorrencia entre processos, mas nao mede a taxa de falha anterior."
  - "O run remoto do commit com este texto ainda nao existe no momento em que ele e escrito."
revisoes_de_ancora:
  - registro: handoff-2026-08-30-sanitizacao-linter-e-homeostase-total
    caminhos:
      - tests/test_lancedb_chroma_dual_rag.py
    parecer: "Ancora reconferida em 2026-12-02. O handoff registrou a formatacao PEP 8 do arquivo; este commit apenas acrescenta um marcador xdist_group no topo, sem alterar os testes nem o contrato que o handoff descreve."
  - registro: registro-2026-09-01-cobertura-nao-executada-declarada
    caminhos:
      - tests/test_ingestao_superseded.py
    parecer: "Ancora reconferida em 2026-12-02. O registro declarou a cobertura nao executada da suite; o marcador xdist_group nao remove nem adiciona cobertura, apenas serializa a execucao dos arquivos que abrem o ChromaDB."
  - registro: registro-2026-09-24-blindagem-ascii-e-harmonizacao-scripts
    caminhos:
      - tests/test_lancedb_chroma_dual_rag.py
    parecer: "Ancora reconferida em 2026-12-02. A blindagem ASCII do arquivo permanece integral; o marcador novo usa apenas caracteres ASCII e nao toca nos textos ja blindados."
  - registro: registro-2026-11-07-auditoria-jules-cloud-saneamento-linters-e-pyproject
    caminhos:
      - tests/test_lancedb_chroma_dual_rag.py
    parecer: "Ancora reconferida em 2026-12-02. A tipagem estrita e a limpeza de avisos do arquivo continuam validas; o marcador de modulo nao introduz Any, cast ou supressao de tipo."
  - registro: registro-2026-11-15-laya-0432-failover-arquitetura-s1
    caminhos:
      - tests/test_lancedb_chroma_dual_rag.py
    parecer: "Ancora reconferida em 2026-12-02. O failover Laya nao depende do agrupamento de workers; o teste de roteamento dual-engine segue verificado, apenas em um unico worker."
  - registro: registro-2026-11-17-fase-5-evolucao-das-forcas-sota
    caminhos:
      - tests/test_lancedb_chroma_dual_rag.py
    parecer: "Ancora reconferida em 2026-12-02. A fase 5 ancorou o arquivo como prova da arquitetura dual-engine; os casos de teste permanecem os mesmos e continuam sendo executados."
  - registro: registro-2026-11-21-blindagem-ascii-e-saneamento-linters
    caminhos:
      - tests/test_lancedb_chroma_dual_rag.py
    parecer: "Ancora reconferida em 2026-12-02. A blindagem ASCII e o saneamento de linters do arquivo nao foram alterados; o marcador acrescentado e ASCII e passa no ruff."
referencias_nao_resolviveis:
  - tests/test_llm_ollama_integracao_real.py
---

## O que falhou

A reexecucao do run `46882877981` (commit `190e0068`) reprovou no job
`Python Lint & Pytest Matrix (3.12)`, no teste
`test_lancedb_chroma_dual_rag.py::test_memory_rag_dual_engine_routing`:

```
MemoryRAG.__init__
  -> chromadb.PersistentClient(path=.claude/agent-memory/.chroma_db)
  -> RustBindingsAPI.stop()
  -> del self.bindings
AttributeError: 'RustBindingsAPI' object has no attribute 'bindings'
```

O mesmo job havia passado na tentativa 1. O erro nao e do codigo do Site: e
uma corrida entre processos do `pytest-xdist`. Tres arquivos instanciam
`MemoryRAG()` no caminho padrao, e o `--dist loadfile` os distribui entre
workers. Cada processo abre o mesmo SQLite do ChromaDB; quando o `start()`
perde a disputa pela migracao, o `stop()` de limpeza tenta apagar
`self.bindings`, que nunca chegou a ser criado, e o erro original desaparece
atras do `AttributeError`.

## Correcao

Os tres arquivos recebem `pytestmark = pytest.mark.xdist_group("rag-chroma")`.
O grupo forca todos eles no mesmo worker, entao a migracao do SQLite deixa de
ser concorrente. E o mesmo padrao ja usado em
`tests/test_llm_ollama_integracao_real.py` para o daemon Ollama.

O marcador nao altera nenhum caso de teste, nenhuma assercao e nenhum caminho
de producao. Nao se tocou em `memory_rag.py` nem em `site-packages`.

## Limites

A correcao elimina a concorrencia entre os tres arquivos, mas nao prova que a
corrida nao possa reaparecer se outro teste passar a instanciar `MemoryRAG()`.
Quem adicionar um quarto arquivo precisa incluir o mesmo grupo. O run remoto com
este commit ainda nao existia quando o texto foi escrito.
