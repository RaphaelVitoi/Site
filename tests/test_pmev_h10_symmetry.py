"""H10 (Pacto Silencioso FT): veredito simetrico por sinal com significancia.

Bug historico: corroborava com qualquer diff<0 (sem piso) mas so falsificava
com diff>0.02, mascarando reversos positivos moderados significativos.
Correcao (spec S1-2): sinal simetrico com p<0.05 nas duas direcoes — o
enunciado e direcional (CL/Vice 3-betam menos), logo o teste e de direcao.
Derivacao: revisao sistematica 2026-12-15 (secao 3.2) + spec de remediacao S1-2.
"""

from engine.pmev_hypothesis_solver_bridge import _h10_ft_entry


def _panel(cl_3b, cl_f, vice_3b, vice_f, oth_3b, oth_f):
    return {
        "n_tourneys": 100,
        "ft_3bet": {
            "cl": {"faced_open": cl_f, "three_bets": cl_3b},
            "vice": {"faced_open": vice_f, "three_bets": vice_3b},
            "other": {"faced_open": oth_f, "three_bets": oth_3b},
        },
    }


def _verdict(panel):
    entry, _, _ = _h10_ft_entry(panel)
    assert entry is not None
    return entry["verdict"]


def test_h10_reverso_moderado_significativo_corroborado():
    # CL/Vice 5% vs outros 6% (diff=-0.01, z~=-4.4, p<0.001): direcao corrobora
    p = _panel(500, 10000, 500, 10000, 1200, 20000)
    assert _verdict(p) == "corroborada"


def test_h10_reverso_acima_do_piso_corroborado():
    # CL/Vice 5% vs outros 8% (diff=-0.03): corrobora
    p = _panel(500, 10000, 500, 10000, 1600, 20000)
    assert _verdict(p) == "corroborada"


def test_h10_direcao_positiva_acima_do_piso_falsificada():
    # CL/Vice 8% vs outros 5% (diff=+0.03): falsifica
    p = _panel(800, 10000, 800, 10000, 1000, 20000)
    assert _verdict(p) == "falsificada"


def test_h10_direcao_positiva_moderada_falsificada():
    # CL/Vice 6% vs outros 5% (diff=+0.01, significativo): exposicao (spec S1-2)
    p = _panel(600, 10000, 600, 10000, 1000, 20000)
    assert _verdict(p) == "falsificada"


def test_h10_borda_bonferroni_inconclusiva():
    # diff=+0.005 com z~2.1 (p~0.03): nao sobrevive a Bonferroni (0.005) -> inconclusiva
    p = _panel(620, 10000, 620, 10000, 1150, 20000)
    assert _verdict(p) == "inconclusiva"
