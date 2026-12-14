"""Sinais de saude da malha -- o que parou de rodar sem que ninguem soubesse.

POR QUE ISTO EXISTE
Medido em 2026-09-17. A malha tem tres instrumentos de auto-observacao, e dois deles falham em silencio:

  1. **Lastro diario** (`NexusSOTA-AgentCalibrationDailyEvaluation`, tarefa do Windows) -- saudavel, 14 dias
     consecutivos sem um buraco. E agnostico de fornecedor: roda mesmo com todos os condutores fora do ar.
  2. **Auditoria de coerencia agentica** -- le o lastro e propoe calibracao. Mora na plataforma do Codex.
     Parou tres dias por falta de cota do veiculo, e **nada avisou**.
  3. **Indice de pendencias** (`record_gate.py`) -- correto e completo, agrega o corpus inteiro. Depende de o
     condutor lembrar de consulta-lo.

O resultado foi o portao de calibracao aberto por cinco dias, com tres vezes o limiar, sem ninguem fechar.
Nao por incapacidade: o instrumento e local e qualquer condutor o executa. **Por falta de sinal.**

O QUE ISTO NAO E
Nao e um quarto mecanismo de medicao. Ele nao mede nada de novo: le o que os tres ja gravam e transforma
silencio em numero. Criar um canal proprio repetiria o defeito que a SS9.2 documenta -- a recomendacao que
ficou catorze dias parada por viver onde nenhum portao olhava. Por isso a saida daqui e impressa pelo
`record_gate.py`, que todo condutor ja roda ao comecar o trabalho.

PRINCIPIO: FALHAR ABERTO
Ausencia de dado vira sinal, nunca silencio. Um lastro que nao pode ser lido e um alerta -- nao um "tudo bem".
E a mesma regra do contrato de evidencia: "nao lido" nunca e "lido como zero".
"""

from __future__ import annotations

import argparse
import asyncio
from dataclasses import dataclass
from datetime import date
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any

RAIZ = Path(__file__).resolve().parents[2]
DIARIO = RAIZ / "reports" / "agent-calibration" / "daily"

# Dias de tolerancia antes de a ausencia virar alerta. A auditoria e diaria; dois dias sem ela ja e anomalia,
# e tres foi exatamente o que passou despercebido em 2026-09-17.
TOLERANCIA_AUDITORIA_DIAS = 2
# O portao de suficiencia abre com 3 sessoes distintas. Ficar aberto alguns dias e normal; uma semana nao.
TOLERANCIA_PORTAO_ABERTO_DIAS = 3

TAREFAS_CRITICAS = ("NexusSOTA-AgentCalibrationDailyEvaluation",)


@dataclass(frozen=True)
class Sinal:
    """Um fato sobre a malha. `grave` separa o que exige acao do que e so informacao."""

    grave: bool
    titulo: str
    detalhe: str
    acao: str = ""

    def linha(self) -> str:
        marca = "ALERTA " if self.grave else "info   "
        texto = f"   {marca} | {self.titulo}\n             {self.detalhe}"
        return f"{texto}\n             -> {self.acao}" if self.acao else texto


def _curto(caminho: Path) -> str:
    """Caminho relativo a raiz quando ele esta dentro dela; absoluto quando nao esta.

    `Path.relative_to` levanta `ValueError` fora da raiz, e um detector de falhas que quebra ao *descrever* a
    falha e pior que nenhum. Medido pelo proprio teste deste modulo, com o lastro num diretorio temporario.
    """
    try:
        return str(caminho.relative_to(RAIZ))
    except ValueError:
        return str(caminho)


def _ultimo_lastro() -> tuple[date | None, dict | None]:
    """Data e conteudo do lastro mais recente. Devolve (None, None) quando nao ha nenhum legivel."""
    if not DIARIO.is_dir():
        return None, None
    candidatos = sorted(DIARIO.glob("????-??-??.json"), reverse=True)
    for arquivo in candidatos:
        try:
            return date.fromisoformat(arquivo.stem), json.loads(arquivo.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
    return None, None


def _ultima_auditoria() -> date | None:
    """Data da auditoria interpretada mais recente: o `.md` diario que so a auditoria escreve.

    O `.json` do mesmo diretorio e o lastro da tarefa do Windows e existe com ou sem auditoria;
    confundir os dois foi o defeito corrigido em 2026-09-18.
    """
    if not DIARIO.is_dir():
        return None
    for arquivo in sorted(DIARIO.glob("????-??-??.md"), reverse=True):
        try:
            return date.fromisoformat(arquivo.stem)
        except ValueError:
            continue
    return None


def _estado_da_tarefa(nome: str) -> tuple[str, str] | None:
    """(estado, ultimo_resultado) da tarefa agendada, ou None quando nao da para consultar."""
    try:
        saida = subprocess.run(
            ["schtasks", "/query", "/tn", nome, "/fo", "csv", "/nh"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if saida.returncode != 0 or not saida.stdout.strip():
        return None
    campos = [c.strip('" ') for c in saida.stdout.strip().splitlines()[0].split('","')]
    return (campos[-1], campos[-2]) if len(campos) >= 3 else None


def _xml_da_tarefa(nome: str) -> Path | None:
    """Arquivo de definicao da tarefa no agendador, quando ele pode ser LIDO.

    `schtasks` responde estado e ultimo resultado, mas e binario e cai inteiro sob
    politica de sandbox: medido em 2026-12-05, `schtasks.exe` esta na blacklist do
    ambiente e a consulta falha em TODA sessao. O sintoma era um `info` permanente
    -- "NAO VERIFICADA" -- que nao distinguia tarefa ausente de consulta proibida,
    e ruido permanente e ruido que se aprende a ignorar.

    O XML do agendador (`%SystemRoot%\\System32\\Tasks\\<nome>`) e arquivo comum: prova
    que a tarefa esta REGISTRADA, com gatilho e acao legiveis. Nao prova estado nem
    ultima execucao -- e por isso o sinal que o usa nao pode se chamar "verificada".
    """
    raiz = Path(os.environ.get("SYSTEMROOT", r"C:\Windows"))
    caminho = raiz / "System32" / "Tasks" / nome
    try:
        if caminho.is_file() and caminho.stat().st_size > 0:
            return caminho
    except OSError:
        return None
    return None


def coletar(hoje: date | None = None) -> list[Sinal]:
    """Le o que os instrumentos ja gravaram e devolve o que esta silenciosamente parado."""
    hoje = hoje or date.today()
    sinais: list[Sinal] = []

    data, lastro = _ultimo_lastro()
    if data is None or lastro is None:
        sinais.append(
            Sinal(
                grave=True,
                titulo="Lastro de calibracao ILEGIVEL ou ausente",
                detalhe=f"Nenhum arquivo valido em {_curto(DIARIO)}.",
                acao="pwsh scripts/ops/New-AgentCalibrationDailyEvidence.ps1",
            )
        )
        return sinais + _sinais_de_tarefas()

    # 1. Ha quantos dias a AUDITORIA (que le o lastro) nao produz resultado.
    #
    # A grandeza e a data do `.md` mais recente -- o artefato que SO a auditoria escreve. Ate 2026-09-18
    # este bloco usava `ultima_calibracao` como proxy, e o proxy mentia nas duas direcoes: a auditoria
    # pode rodar todo dia e concluir "dados insuficientes" sem calibrar (alarme falso), e uma calibracao
    # registrada a mao renova a data sem que a auditoria rode (silencio falso). Foi o segundo que
    # aconteceu: a calibracao de 09-17 limpou este sinal com a auditoria parada desde 09-13.
    auditoria = _ultima_auditoria()
    if auditoria is None:
        sinais.append(
            Sinal(
                grave=True,
                titulo="Nenhuma auditoria de calibracao encontrada",
                detalhe=f"Nenhum AAAA-MM-DD.md em {_curto(DIARIO)}. O lastro existe e ninguem o le.",
                acao="Qualquer condutor assume: o instrumento e local (PowerShell 7), nao do fornecedor.",
            )
        )
    else:
        dias = (hoje - auditoria).days
        if dias > TOLERANCIA_AUDITORIA_DIAS:
            sinais.append(
                Sinal(
                    grave=True,
                    titulo=f"Auditoria de calibracao parada ha {dias} dia(s)",
                    detalhe=(
                        f"Ultima auditoria interpretada em {auditoria}. Ela mora na plataforma do Codex e "
                        "cai junto com a cota do veiculo, sem aviso. O lastro continua sendo gravado."
                    ),
                    acao="Qualquer condutor assume: o instrumento e local (PowerShell 7), nao do fornecedor.",
                )
            )

    # 2. O portao de suficiencia esta aberto e ninguem fechou.
    if lastro.get("calibration_planning_permitted"):
        sessoes = lastro.get("sessoes_com_feedback_count", "?")
        atraso = (hoje - data).days
        sinais.append(
            Sinal(
                grave=atraso > TOLERANCIA_PORTAO_ABERTO_DIAS,
                titulo="Portao de calibracao ABERTO",
                detalhe=(
                    f"{sessoes} sessoes distintas com feedback (limiar 3), medido em {data}. "
                    "Aberto significa que ha base para planejar calibracao, nao que ela foi feita."
                ),
                acao="Propor a calibracao ao Tier 0; o registro no ledger exige arbitragem dele.",
            )
        )

    # 3. Lastro atrasado. A tarefa grava as 23:59, entao faltar o dia corrente
    #    e o estado ESPERADO durante ~24h -- emitir um sinal para isso era ruido
    #    diario medido em 2026-11-13 (aparecia em todo commit feito antes das
    #    23:59, sempre "informativo", nunca acionavel). So a partir de DOIS dias
    #    de atraso ha anomalia de verdade; um dia e o calendario, nao a falha.
    atraso = (hoje - data).days
    if atraso > 1:
        sinais.append(
            Sinal(
                grave=True,
                titulo=f"Lastro mais recente e de {data} ({atraso} dias de atraso)",
                detalhe=(
                    "A tarefa grava as 23:59; um dia de atraso e o estado esperado ate la. "
                    "Dois dias ou mais sem lastro novo e anomalia."
                ),
                acao="pwsh scripts/ops/New-AgentCalibrationDailyEvidence.ps1",
            )
        )

    return sinais + _sinais_de_tarefas()


def _sinais_de_tarefas() -> list[Sinal]:
    """As tarefas agendadas que sustentam o lastro. Nao conseguir consultar tambem e sinal."""
    saida: list[Sinal] = []
    for nome in TAREFAS_CRITICAS:
        estado = _estado_da_tarefa(nome)
        if estado is None:
            xml = _xml_da_tarefa(nome)
            if xml is not None:
                saida.append(
                    Sinal(
                        grave=False,
                        titulo=f"Tarefa '{nome}' registrada, estado de execucao nao conferivel",
                        detalhe=(
                            f"schtasks indisponivel nesta sessao; definicao lida em {_curto(xml)}. "
                            "Registro e gatilho provados; ultima execucao e resultado NAO verificados."
                        ),
                    )
                )
                continue
            saida.append(
                Sinal(
                    grave=False,
                    titulo=f"Tarefa '{nome}' NAO VERIFICADA",
                    detalhe="schtasks indisponivel e definicao ilegivel. Nao verificado nunca e aprovado.",
                )
            )
            continue
        situacao, ultimo = estado
        if situacao.strip().lower() not in {"ready", "pronto", "running", "em execucao"}:
            saida.append(
                Sinal(
                    grave=True,
                    titulo=f"Tarefa '{nome}' em estado '{situacao}'",
                    detalhe=f"Ultima execucao: {ultimo}. Sem ela o lastro para de ser gravado.",
                    acao="pwsh scripts/ops/Register-AgentCalibrationDailyTask.ps1",
                )
            )
    return saida


def imprimir(hoje: date | None = None) -> None:
    """Saida para o canal que todo condutor ja ve. Nao decide nada -- so impede que o silencio passe."""
    sinais = coletar(hoje)
    if not sinais:
        print("\n[SAUDE DA MALHA] Nenhum instrumento parado em silencio.\n")
        return
    graves = sum(1 for s in sinais if s.grave)
    print(f"\n[SAUDE DA MALHA] {len(sinais)} sinal(is), {graves} grave(s). Nao bloqueiam o commit.")
    for sinal in sinais:
        print(sinal.linha())
    print("   info = observacao ainda nao classificada -- ruido a identificar, nao aprovado.")
    print("   ALERTA = fato grave medido -- exige acao. Todo sinal reincide ate ser respondido.\n")


def notificar_n8n(
    sinais: list[Sinal],
    *,
    hoje: date | None = None,
    webhook_path: str | None = None,
) -> dict[str, Any]:
    """Envia alertas graves de saude_da_malha para o webhook n8n quando configurado."""
    graves = [s for s in sinais if s.grave]
    if not graves:
        return {"dispatched": False, "reason": "no_grave_signals"}

    try:
        from core.mesh_integrations import N8NBridge
    except ImportError:
        if str(RAIZ) not in sys.path:
            sys.path.insert(0, str(RAIZ))
        from core.mesh_integrations import N8NBridge

    if not N8NBridge.is_configured():
        return {"dispatched": False, "reason": "n8n_not_configured"}

    target_path = (
        webhook_path or os.environ.get("N8N_ALERTS_WEBHOOK_PATH", "").strip() or N8NBridge.default_webhook_path()
    ).lstrip("/")
    if not target_path:
        return {"dispatched": False, "reason": "no_webhook_path"}

    payload = {
        "event_type": "mesh_health_alert",
        "severity": "critical",
        "task_id": f"SAUDE-{(hoje or date.today()).isoformat()}",
        "agent": "saude_da_malha",
        "summary": f"{len(graves)} alerta(s) grave(s) em saude_da_malha",
        "alerts": [{"titulo": s.titulo, "detalhe": s.detalhe, "acao": s.acao} for s in graves],
    }
    try:
        res = asyncio.run(N8NBridge.dispatch_event(payload, webhook_path=target_path))
        return {
            "dispatched": res.dispatched,
            "status_code": res.status_code,
            "target": res.target,
            "grave_count": len(graves),
        }
    except Exception as exc:  # noqa: BLE001
        return {"dispatched": False, "reason": type(exc).__name__}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sinais de saude da malha SOTA.")
    parser.add_argument("--notify-n8n", action="store_true", help="Despacha alertas graves para o webhook n8n.")
    args = parser.parse_args()
    imprimir()
    if args.notify_n8n:
        notificar_n8n(coletar())
