"""Métricas operacionais em janela deslizante — base do ROI medido.

Sem dependência externa (Prometheus opcional). Cálculo de percentis por
sort determinístico sobre deque limitado: O(n log n) com n <= window.
ROI não é declarado; é lido de snapshot(): latência p50/p99, vazão, erros.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
import threading
import time
from typing import Any


@dataclass
class _Janela:
    latencias_ms: deque[float] = field(default_factory=deque)
    erros: deque[int] = field(default_factory=deque)
    por_backend: dict[str, int] = field(default_factory=dict)


class Metrics:
    """Coletor thread-safe de latência, erros e contagem por backend.

    Backends observados: 'httpx' (primário), 'httpx-retry', 'aiohttp-failover'.
    """

    def __init__(self, window: int = 5000) -> None:
        if window < 1:
            raise ValueError("window deve ser >= 1")
        self._window = window
        self._j = _Janela()
        self._lock = threading.Lock()
        self._inicio = time.monotonic()
        self._total = 0

    def observe(self, latencia_ms: float, backend: str, erro: bool = False) -> None:
        """Registra uma requisição concluída."""
        with self._lock:
            self._j.latencias_ms.append(latencia_ms)
            if len(self._j.latencias_ms) > self._window:
                self._j.latencias_ms.popleft()
            self._j.erros.append(1 if erro else 0)
            if len(self._j.erros) > self._window:
                self._j.erros.popleft()
            self._j.por_backend[backend] = self._j.por_backend.get(backend, 0) + 1
            self._total += 1

    @staticmethod
    def _percentil(sorted_vals: list[float], p: float) -> float:
        if not sorted_vals:
            return 0.0
        idx = (len(sorted_vals) - 1) * p
        lo = int(idx)
        hi = min(lo + 1, len(sorted_vals) - 1)
        frac = idx - lo
        return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * frac

    def snapshot(self) -> dict[str, Any]:
        """Retrato imediato do estado observado — sem estimativa."""
        with self._lock:
            vals = sorted(self._j.latencias_ms)
            n = len(vals)
            elapsed = time.monotonic() - self._inicio
            erros = sum(self._j.erros)
            return {
                "total_observacoes": self._total,
                "janela_n": n,
                "janela_ms": {
                    "p50": round(self._percentil(vals, 0.50), 3),
                    "p95": round(self._percentil(vals, 0.95), 3),
                    "p99": round(self._percentil(vals, 0.99), 3),
                    "max": round(vals[-1], 3) if vals else 0.0,
                },
                "taxa_erros_janela": round(erros / n, 6) if n else 0.0,
                "requisicoes_por_s_janela": round(n / elapsed, 3) if elapsed > 0 else 0.0,
                "por_backend": dict(self._j.por_backend),
                "uptime_s": round(elapsed, 3),
            }

    def reset(self) -> None:
        with self._lock:
            self._j = _Janela()
            self._inicio = time.monotonic()
            self._total = 0
