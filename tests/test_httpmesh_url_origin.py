"""Regressao SSRF: `path` relativo nunca troca a origem do upstream configurado.

O `/proxy/{path}` repassa o path cru para `ResilientGateway.request`. Antes do
fix, `urljoin(base, path)` aceitava URL absoluta e a requisicao saia para o host
embutido (metadata de cloud, rede interna). `path` e caminho, nao destino.
"""

import pytest

from httpmesh import Config, ResilientGateway


def _gw() -> ResilientGateway:
    return ResilientGateway(Config(upstream_base_url="http://127.0.0.1:8732"))


def test_path_absoluto_nao_troca_a_origem() -> None:
    gw = _gw()
    with pytest.raises(ValueError, match="escapa do upstream"):
        gw._url("http://169.254.169.254/latest/meta-data")


def test_path_com_esquema_https_recusado() -> None:
    gw = _gw()
    with pytest.raises(ValueError, match="escapa do upstream"):
        gw._url("https://evil.example/coleta")


def test_path_relativo_preserva_a_origem() -> None:
    gw = _gw()
    assert gw._url("api/v1/health") == "http://127.0.0.1:8732/api/v1/health"
    assert gw._url("/api/v1/health") == "http://127.0.0.1:8732/api/v1/health"


def test_path_ausente_devolve_o_base() -> None:
    assert _gw()._url(None) == "http://127.0.0.1:8732/"
