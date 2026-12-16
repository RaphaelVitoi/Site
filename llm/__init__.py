"""LLM -- Camada de inferencia, pools de chaves e roteamento cognitivo.

Unwiring Etapa 3B: o reexport lazy de llm.antigravity_sdk_bridge foi removido.
Nomes legados (AntigravityAgentBridge, default_bridge etc.) levantam
AttributeError nomeado via __getattr__ abaixo; importe do submódulo
llm.antigravity_sdk_bridge diretamente.
"""

from typing import Any

__all__: list[str] = []


def __getattr__(name: str) -> Any:
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
