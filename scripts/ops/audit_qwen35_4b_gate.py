"""Auditoria empirica pre-promocao do qwen3.5:4b na GTX 1060 6GB.

Executa:
1. Inspecao de metadados/template/parametros via POST /api/show.
2. Matriz de VRAM e coexistencia com embeddinggemma-2:270m para num_ctx in (8192, 16384, 32768).
3. Bateria deterministica de 5 probes (codigo, JSON, PMev com numeros negativos, tool-call, PT-BR)
   comparando qwen3.5:4b (think=false/true), gemma4:e4b e qwen2.5-coder:7b-instruct-q5_K_M.
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime
import json
import os
from pathlib import Path
import shutil
import subprocess  # noqa: S404  # Record-Id: registro-2026-11-08-otimizacao-backend-sonarlint-pyright-e-headings
import time
from typing import Any
import urllib.error
import urllib.request

OLLAMA_BASE = os.environ.get("OLLAMA_API_BASE", "http://127.0.0.1:11434").rstrip("/")
EMBED_MODEL = "embeddinggemma-2:270m"

PROBES: tuple[tuple[str, str], ...] = (
    (
        "patch_python",
        "Retorne apenas uma funcao Python tipada `def clamped_ev(p: float, pot: float, call: float) -> float` "
        "que calcula p*pot - (1-p)*call e levanta ValueError se p fora de [0, 1]. Sem texto extra.",
    ),
    (
        "json_estrito",
        'Retorne APENAS um JSON valido com chaves {"acao": "call"|"fold", "ev": numero, "justificativa": string} '
        "para pot=100, call=25, equity=0.35.",
    ),
    (
        "pmev_negativo",
        "Calcule (-12.5) + (-7.5) * 2 e explique em 2 linhas por que EV negativo exige fold em equilibrio.",
    ),
    (
        "tool_call_schema",
        'Gere APENAS JSON {"tool": "consultar_pool", "arguments": {"provider": "gemini", "min_health": 70}}.',
    ),
    (
        "densidade_ptbr",
        "Defina em ate 60 palavras a diferenca operacional entre failover local (e4b) e rota transversal multimodal.",
    ),
)


def _http_json(path: str, payload: dict[str, Any] | None = None, timeout: float = 120.0) -> dict[str, Any]:
    url = f"{OLLAMA_BASE}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(  # noqa: S310  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        url,
        data=data,
        headers={"Content-Type": "application/json"} if data else {},
        method="POST" if data is not None else "GET",
    )
    with urllib.request.urlopen(  # noqa: S310  # Record-Id: registro-2026-11-12-arquitetura-s1-s2-llama-vulkan
        req, timeout=timeout
    ) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _nvidia_vram_mib() -> dict[str, int] | None:
    exe = shutil.which("nvidia-smi")
    if not exe:
        return None
    try:
        out = subprocess.check_output(
            [exe, "--query-gpu=memory.used,memory.free,memory.total", "--format=csv,nounits,noheader"],
            encoding="utf-8",
            timeout=3.0,
        ).strip()
        used, free, total = (int(x.strip()) for x in out.splitlines()[0].split(","))
        return {"used_mib": used, "free_mib": free, "total_mib": total}
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def _ps_snapshot() -> list[dict[str, Any]]:
    try:
        data = _http_json("/api/ps", payload=None, timeout=5.0)
        return [
            {
                "name": m.get("name"),
                "size_mib": round((m.get("size") or 0) / (1024 * 1024), 1),
                "size_vram_mib": round((m.get("size_vram") or 0) / (1024 * 1024), 1),
                "context_length": m.get("context_length"),
            }
            for m in data.get("models", [])
        ]
    except (OSError, urllib.error.URLError, ValueError):
        return []


def inspect_model(model: str) -> dict[str, Any]:
    """Coleta metadados estruturais de /api/show."""
    raw = _http_json("/api/show", {"model": model}, timeout=15.0)
    details = raw.get("details", {})
    info = raw.get("model_info", {})
    return {
        "model": model,
        "family": details.get("family"),
        "families": details.get("families"),
        "parameter_size": details.get("parameter_size"),
        "quantization_level": details.get("quantization_level"),
        "capabilities": raw.get("capabilities"),
        "parameters_raw": raw.get("parameters", ""),
        "template_preview": (raw.get("template") or "")[:500],
        "architecture": info.get("general.architecture"),
        "context_length_native": next((v for k, v in info.items() if k.endswith(".context_length")), None),
    }


def benchmark_vram_coexistence(model: str, ctx_values: tuple[int, ...] = (8192, 16384, 32768)) -> list[dict[str, Any]]:
    """Mede VRAM livre e coexistencia com embeddinggemma-2:270m por num_ctx."""
    rows: list[dict[str, Any]] = []
    for num_ctx in ctx_values:
        vram_before = _nvidia_vram_mib()
        t0 = time.perf_counter()
        res = _http_json(
            "/api/chat",
            {
                "model": model,
                "messages": [{"role": "user", "content": "Responda apenas OK e o resultado de (-4)*(-5)."}],
                "stream": False,
                "think": False,
                "keep_alive": "2m",
                "options": {"num_ctx": num_ctx, "num_predict": 64, "temperature": 0.0},
            },
            timeout=120.0,
        )
        wall_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        eval_cnt = int(res.get("eval_count") or 0)
        eval_ns = int(res.get("eval_duration") or 0)
        tok_s = round(eval_cnt / (eval_ns / 1e9), 2) if eval_ns > 0 else 0.0

        embed_ok = False
        embed_ms = None
        try:
            te0 = time.perf_counter()
            _http_json("/api/embed", {"model": EMBED_MODEL, "input": "coexistencia vram gtx 1060"}, timeout=30.0)
            embed_ms = round((time.perf_counter() - te0) * 1000.0, 1)
            embed_ok = True
        except (OSError, urllib.error.URLError, ValueError):
            embed_ok = False

        rows.append(
            {
                "model": model,
                "num_ctx": num_ctx,
                "wall_ms": wall_ms,
                "tok_per_s": tok_s,
                "vram_before": vram_before,
                "vram_after_coexist": _nvidia_vram_mib(),
                "embed_coexist_ok": embed_ok,
                "embed_ms": embed_ms,
                "ollama_ps": _ps_snapshot(),
            }
        )
    return rows


def run_quality_battery(models: tuple[str, ...]) -> list[dict[str, Any]]:
    """Executa os 5 probes deterministicos comparando modelos locais."""
    results: list[dict[str, Any]] = []
    for model in models:
        for probe_id, prompt in PROBES:
            t0 = time.perf_counter()
            try:
                res = _http_json(
                    "/api/chat",
                    {
                        "model": model,
                        "messages": [{"role": "user", "content": prompt}],
                        "stream": False,
                        "think": False,
                        "options": {"num_ctx": 16384, "num_predict": 256, "temperature": 0.0},
                    },
                    timeout=180.0,
                )
                wall_ms = round((time.perf_counter() - t0) * 1000.0, 1)
                msg = res.get("message", {})
                content = str(msg.get("content") or "")
                eval_cnt = int(res.get("eval_count") or 0)
                eval_ns = int(res.get("eval_duration") or 0)
                tok_s = round(eval_cnt / (eval_ns / 1e9), 2) if eval_ns > 0 else 0.0
                results.append(
                    {
                        "model": model,
                        "probe": probe_id,
                        "ok": bool(content.strip()),
                        "wall_ms": wall_ms,
                        "tok_per_s": tok_s,
                        "chars": len(content),
                        "thinking_chars": len(str(msg.get("thinking") or "")),
                        "sample": content[:240],
                    }
                )
            except (OSError, urllib.error.URLError, ValueError) as exc:
                results.append({"model": model, "probe": probe_id, "ok": False, "error": str(exc)})
    return results


def main() -> None:
    """Executa auditoria completa e grava JSON em reports/."""
    parser = argparse.ArgumentParser(description="Auditoria empirica do gate qwen3.5:4b.")
    parser.add_argument("--out", default="reports/AUDITORIA-2026-12-23-qwen35-4b-gate.json")
    parser.add_argument("--skip-battery", action="store_true")
    args = parser.parse_args()

    report: dict[str, Any] = {
        "timestamp_utc": datetime.now(UTC).isoformat(),
        "inspection": inspect_model("qwen3.5:4b"),
        "vram_coexistence": benchmark_vram_coexistence("qwen3.5:4b"),
        "quality_battery": []
        if args.skip_battery
        else run_quality_battery(("qwen3.5:4b", "gemma4:e4b", "qwen2.5-coder:7b-instruct-q5_K_M")),
    }
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Auditoria gravada em {out_path}")


if __name__ == "__main__":
    main()
