import logging
from pathlib import Path
import sys

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("RAG_INGESTION")

# Execucao como script (scripts/utils/): garante a raiz do repo no path p/ memory.rag.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))


def ingest_research_docs():
    """Ingere research/**/*.md|txt na tabela LanceDB `research_docs`.

    Substituicao do backend ChromaDB (aposentado por decisao do Tier 0):
    a colecao `research_docs` vive agora no LanceDB unico da base
    (data/lancedb), com embedding deterministico 384d de memory.rag.
    """
    from memory.rag import DeterministicHashEmbedding, LanceDBBackend, build_provenance_gate_for_db

    base_dir = Path(__file__).parent.parent.parent.resolve()
    research_dir = base_dir / "research"

    if not research_dir.exists():
        logger.error(f"[ERRO] Diretorio de pesquisa nao encontrado: {research_dir}")
        return

    logger.info("=== [SOTA] INICIANDO INGESTAO VETORIAL (LanceDB) ===")
    logger.info(f"Alvo: {research_dir}")

    documents: list[str] = []
    ids: list[str] = []
    metadatas: list[dict[str, str]] = []

    for file_path in sorted(research_dir.glob("**/*")):
        if file_path.is_file() and file_path.suffix.lower() in [".md", ".txt"]:
            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
                if not content.strip():
                    continue

                rel = file_path.relative_to(base_dir).as_posix()
                documents.append(content)
                # id = caminho relativo (evita colisao de basename entre subdirs;
                # o upsert por id impede duplicacao em re-execucoes apos edicao).
                ids.append(rel)
                metadatas.append({"agent": "research", "source": rel, "channel": "external"})
                logger.info(f"  + Quantizado: {file_path.name} ({len(content)} bytes)")
            except Exception as e:  # noqa: BLE001
                logger.warning(f"  ! Falha ao ler {file_path.name}: {e}")

    if documents:
        logger.info(f"Gravando {len(documents)} vetores na tabela 'research_docs'...")
        vectors = DeterministicHashEmbedding()(documents)
        backend = LanceDBBackend(
            table_name="research_docs",
            provenance_gate=build_provenance_gate_for_db(),
        )
        backend.upsert_records(ids=ids, texts=documents, vectors=vectors, metadatas=metadatas)
        logger.info("=== INGESTAO CONCLUIDA COM FRICCAO ZERO ===")
    else:
        logger.info("Nenhum artefato textual encontrado para ingestao.")


if __name__ == "__main__":
    ingest_research_docs()
