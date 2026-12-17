"""Circuit breaker determinístico (3 estados), sem relógio wall-clock implícito.

Fecha depois de cb_recovery_timeout_s com sondas limitadas em HALF_OPEN.
Usado para decidir QUANDO o aiohttp assume como failover — não é o cliente
padrão. Estado é single-flight por instância; o gateway é único por processo.
"""

from __future__ import annotations

from enum import StrEnum
import threading
import time


class CircuitState(StrEnum):
    FECHADO = "fechado"
    ABERTO = "aberto"
    MEIO_ABERTO = "meio_aberto"


class CircuitBreaker:
    """Protege o upstream: falhas acumuladas abrem o circuito.

    argumentos:
        failure_threshold: falhas consecutivas em FECHADO para abrir.
        recovery_timeout_s: espera mínima em ABERTO antes de sondar.
        half_open_max_calls: sondas máximas em MEIO_ABERTO.
    """

    def __init__(
        self,
        failure_threshold: int = 5,
        recovery_timeout_s: float = 10.0,
        half_open_max_calls: int = 2,
    ) -> None:
        if failure_threshold < 1 or half_open_max_calls < 1 or recovery_timeout_s < 0:
            raise ValueError("parâmetros de circuit breaker inválidos")
        self._limiar = failure_threshold
        self._recuperacao = recovery_timeout_s
        self._max_sondas = half_open_max_calls
        self._estado = CircuitState.FECHADO
        self._falhas = 0
        self._sondas = 0  # sondas emitidas em MEIO_ABERTO
        self._sucessos_sonda = 0  # sondas bem-sucedidas em MEIO_ABERTO
        self._aberto_em = 0.0
        self._lock = threading.Lock()

    @property
    def state(self) -> CircuitState:
        with self._lock:
            return self._estado

    def permite_primario(self) -> bool:
        """True = HTTPX primário pode tentar; False = usar failover."""
        with self._lock:
            if self._estado is CircuitState.FECHADO:
                return True
            if self._estado is CircuitState.ABERTO:
                if time.monotonic() - self._aberto_em >= self._recuperacao:
                    self._estado = CircuitState.MEIO_ABERTO
                    self._sondas = 0
                    self._sucessos_sonda = 0
                    return True
                return False
            # MEIO_ABERTO: número limitado de sondas
            if self._sondas < self._max_sondas:
                self._sondas += 1
                return True
            return False

    def registra_sucesso(self) -> None:
        with self._lock:
            if self._estado is CircuitState.MEIO_ABERTO:
                self._sucessos_sonda += 1
                if self._sucessos_sonda >= self._max_sondas:
                    self._estado = CircuitState.FECHADO
                    self._falhas = 0
                    self._sondas = 0
                    self._sucessos_sonda = 0
            elif self._estado is CircuitState.FECHADO:
                self._falhas = 0

    def registra_falha(self) -> None:
        with self._lock:
            if self._estado is CircuitState.MEIO_ABERTO:
                self._aberto_em = time.monotonic()
                self._estado = CircuitState.ABERTO
                self._sondas = 0
                self._sucessos_sonda = 0
                return
            self._falhas += 1
            if self._falhas >= self._limiar:
                self._aberto_em = time.monotonic()
                self._estado = CircuitState.ABERTO
                self._sondas = 0
                self._sucessos_sonda = 0

    def snapshot(self) -> dict[str, object]:
        with self._lock:
            return {
                "estado": self._estado.value,
                "falhas_consecutivas": self._falhas,
                "sondas_meio_aberto": self._sondas,
                "sucessos_meio_aberto": self._sucessos_sonda,
            }

    def reset(self) -> None:
        with self._lock:
            self._estado = CircuitState.FECHADO
            self._falhas = 0
            self._sondas = 0
            self._sucessos_sonda = 0
            self._aberto_em = 0.0
