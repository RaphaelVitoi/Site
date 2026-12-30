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

from dataclasses import dataclass
from datetime import date, datetime, timedelta
import json
import os
from pathlib import Path
import re
import socket
import subprocess

RAIZ = Path(__file__).resolve().parents[2]
DIARIO = RAIZ / "reports" / "agent-calibration" / "daily"
_DIARIO_PADRAO = DIARIO
_SUBPATH_PRIVADO = Path("site-ops") / "agent-calibration" / "daily"


def resolver_diario(raiz: Path = RAIZ) -> Path:
    """Resolve leitura do diario: env -> raiz-multiprojeto (se populado) -> fallback local."""
    local = raiz / "reports" / "agent-calibration" / "daily"
    env_dir = os.environ.get("NEXUS_PRIVATE_REPORTS_DIR", "").strip()
    if env_dir:
        candidato = Path(env_dir) / _SUBPATH_PRIVADO
        if any(candidato.glob("????-??-??.json")) or not local.is_dir():
            return candidato
        return local
    privado = raiz.parent / "relatorios" / _SUBPATH_PRIVADO
    if privado.is_dir() and any(privado.glob("????-??-??.json")):
        return privado
    return local


def _diario_ativo() -> Path:
    if DIARIO != _DIARIO_PADRAO:
        return DIARIO
    return resolver_diario(RAIZ)


# Dias de tolerancia antes de a ausencia virar alerta. A auditoria e diaria; dois dias sem ela ja e anomalia,
# e tres foi exatamente o que passou despercebido em 2026-09-17.
TOLERANCIA_AUDITORIA_DIAS = 2
# O portao de suficiencia abre com 3 sessoes distintas. Ficar aberto alguns dias e normal; uma semana nao.
TOLERANCIA_PORTAO_ABERTO_DIAS = 3

TAREFAS_CRITICAS = ("NexusSOTA-AgentCalibrationDailyEvaluation",)

# Sinais extras (plano P0 item 16, 2026-12-29): tetos de contexto da raiz
# multiprojeto, portas declaradas sempre ativas do gateway compartilhado e
# recorrencia de pendencias em pendencias/<condutor>/. Os caminhos moram fora
# do repo Site; num checkout do Site isolado eles nao existem -- ausencia ai
# e ausencia de escopo, nao sinal. Presentes e ilegiveis, falham aberto.
LIMITE_CONTEXTO = RAIZ.parent / "nucleo" / "limites_de_contexto.json"
OCUPACAO_GRAVE_PCT = 90.0
PORTAS_CRITICAS: tuple[tuple[int, str], ...] = (
    (8933, "Gateway MCP compartilhado"),
    (8931, "Playwright MCP"),
)
GATEWAY_REPAIR_SCRIPT = RAIZ.parent / "scripts" / "ops" / "Repair-SharedMcpGateway.ps1"
PENDENCIAS = RAIZ.parent / "pendencias"
LIMIAR_RECORRENCIA_PENDENCIA = 3
JANELA_RECORRENCIA_PENDENCIA_DIAS = 30

# Canario semanal da frota (pendencia virtus 2026-12-29, item 57): a sonda
# `canario_semanal.py` grava selos `kind=canario` no ledger de despachos ja
# existente (sem canal paralelo, sem backfill). O detector consome a idade do
# ultimo selo VERDE por bot; cadencia semanal com tolerancia de 9 dias.
try:
    from scripts.ops.canario_semanal import FROTA as CANARY_BOTS
except ImportError:  # pragma: no cover - invocacao direta `python scripts/ops/saude_da_malha.py`
    from canario_semanal import FROTA as CANARY_BOTS  # type: ignore[import-not-found,no-redef]

CANARY_STAMPS = RAIZ / "data" / "hm2" / "orca_dispatch_stamps.jsonl"
TOLERANCIA_CANARIO_DIAS = 9
_CAMPO_ESTADO_PENDENCIA = re.compile(r"^-?\s*\*\*Estado:\*\*\s*(?P<valor>.*)$", re.MULTILINE | re.IGNORECASE)
_ESTADOS_ENCERRAMENTO_ESTRUTURAL = frozenset({"reparada", "recusada"})
_QUALIFICADORES_PENDENCIA = frozenset(
    {
        "recorrencia",
        "divergencia",
        "divergente",
        "streamablehttp",
        "type",
        "sem",
        "pendencia",
        "sincronizar",
        "nucleo",
    }
)

# `schtasks.exe` esta na blacklist de programas do ambiente desde 2026-05-12,
# medido em 2026-12-05 (ver docstring de `_xml_da_tarefa`). O sandbox encerra o
# processo com SIGTERM -- que NAO e OSError/SubprocessError -- antes do
# `try/except` de `_estado_da_tarefa` poder agir. Isso travava o pre-commit de
# cada commit do repo, inclusive o gate de registro, desde 2026-12-05.
# Caminho principal desde 2026-12-17: COM (`Schedule.Service`) via pywin32, que
# le estado e ultima execucao sem binario externo (medido ~0,15 s no venv).
# `schtasks` segue opt-in para sessoes onde o binario e realmente executavel:
#   SOTA_SCHTASKS_ENABLED=1  -> consulta o estado (comportamento historico)
#   ausente / 0              -> nao invoca o binario; o chamador usa COM e, se
#                               falhar, o XML como fallback
SCHTASKS_HABILITADO = os.environ.get("SOTA_SCHTASKS_ENABLED", "0").strip().lower() in {
    "1",
    "true",
    "sim",
    "yes",
}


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
    diario = _diario_ativo()
    if not diario.is_dir():
        return None, None
    candidatos = sorted(diario.glob("????-??-??.json"), reverse=True)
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
    diario = _diario_ativo()
    if not diario.is_dir():
        return None
    for arquivo in sorted(diario.glob("????-??-??.md"), reverse=True):
        try:
            return date.fromisoformat(arquivo.stem)
        except ValueError:
            continue
    return None


# Enumeracao de TASK_STATE do Task Scheduler (Schedule.Service).
_ESTADOS_TAREFA_COM = {0: "Unknown", 1: "Disabled", 2: "Queued", 3: "Ready", 4: "Running"}


def _estado_via_com(nome: str) -> tuple[str, str] | None:
    """(estado, ultimo_inicio) pela API COM do Task Scheduler, sem binario externo.

    Medido em 2026-12-17: `schtasks.exe` segue na blacklist do sandbox, mas o
    objeto COM `Schedule.Service` responde estado, ultima execucao e resultado
    em ~0,15 s com o pywin32 ja instalado no venv. Falha aberta: sem pywin32 ou
    com erro COM devolve None, e o chamador cai no fallback XML.
    """
    try:
        import win32com.client  # type: ignore[import-not-found]  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
    except ImportError:
        return None
    try:
        servico = win32com.client.Dispatch("Schedule.Service")
        servico.Connect()
        tarefa = servico.GetFolder("\\").GetTask(nome)
        situacao = _ESTADOS_TAREFA_COM.get(int(tarefa.State), f"State{tarefa.State}")
        return situacao, str(tarefa.LastRunTime)
    except Exception:  # noqa: BLE001 -- COM levanta com_error e variantes; falha aberta  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
        return None


def _estado_da_tarefa(nome: str) -> tuple[str, str] | None:
    """(estado, ultimo_resultado) da tarefa agendada, ou None quando nao da para consultar.

    Caminho principal: COM (`_estado_via_com`), que nao depende de binario
    barrado. `schtasks` continua opt-in porque o SIGTERM do sandbox bypassa o
    try/except. Se ambos falharem, `_sinais_de_tarefas` usa o fallback XML.
    """
    estado = _estado_via_com(nome)
    if estado is not None:
        return estado
    if not SCHTASKS_HABILITADO:
        return None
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


def _medido_do_alvo(alvo: dict[str, object], ancora: str | None) -> int | None:
    """Valor medido do alvo na ancora global de limites, ou None fora dela.

    A ancora e o `medido_em` global do arquivo: alvo sem medicao nessa data
    esta fora da janela corrente (ex.: diario rotacionado) e nao se compara
    com o teto de hoje. Sem ancora declarada, vale a medicao datada mais nova.
    """
    candidatas: list[tuple[str, int]] = []
    for chave, valor in alvo.items():
        if not chave.startswith("medido_em_") or not isinstance(valor, int) or isinstance(valor, bool):
            continue
        candidatas.append((chave, valor))
    if not candidatas:
        return None
    if ancora:
        chave_alvo = f"medido_em_{ancora.replace('-', '_')}"
        return dict(candidatas).get(chave_alvo)
    candidatas.sort()
    return candidatas[-1][1]


def _sinal_limite_alvo(nome: str, alvo: object, ancora: str | None) -> Sinal | None:
    if not isinstance(alvo, dict):
        return None
    teto = alvo.get("teto")
    medido = _medido_do_alvo(alvo, ancora)
    if not isinstance(teto, int) or isinstance(teto, bool) or teto <= 0 or medido is None:
        return None
    ocupacao = medido / teto * 100
    if ocupacao < OCUPACAO_GRAVE_PCT:
        return None
    unidade = alvo.get("unidade")
    unidade = unidade if isinstance(unidade, str) else "?"
    return Sinal(
        grave=True,
        titulo=f"Teto de contexto a {ocupacao:.1f}% em {nome}",
        detalhe=(
            f"Medido {medido}/{teto} {unidade} na ancora medido_em {ancora}. "
            "O teto e cap duro verificado por teste na raiz; a proxima adicao quebra o portao."
        ),
        acao="Comprimir o arquivo ou relocar bloco para anexo antes de crescer; conferir o teste de limites da raiz.",
    )


def _sinais_limites() -> list[Sinal]:
    """Alvo a >=90% do teto duro de contexto: a proxima edicao quebra o portao."""
    if not LIMITE_CONTEXTO.is_file():
        return []
    try:
        dados = json.loads(LIMITE_CONTEXTO.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return [
            Sinal(
                grave=True,
                titulo="Limites de contexto ILEGIVEL",
                detalhe=f"{_curto(LIMITE_CONTEXTO)} presente mas ilegivel. Nao lido nunca e lido como em ordem.",
                acao="Reparar o arquivo na raiz multiprojeto; tetos sao fonte unica em nucleo/limites_de_contexto.json.",
            )
        ]
    if not isinstance(dados, dict):
        return []
    ancora_bruta = dados.get("medido_em")
    ancora = ancora_bruta if isinstance(ancora_bruta, str) else None
    alvos = dados.get("alvos")
    if not isinstance(alvos, dict):
        return []
    saida: list[Sinal] = []
    for nome, alvo in alvos.items():
        sinal = _sinal_limite_alvo(nome, alvo, ancora)
        if sinal is not None:
            saida.append(sinal)
    return saida


def _porta_aberta(porta: int) -> bool:
    """Conexao TCP curta em loopback: prova de escuta, nao de protocolo."""
    try:
        with socket.create_connection(("127.0.0.1", porta), timeout=0.5):
            return True
    except OSError:
        return False


def _sinais_portas() -> list[Sinal]:
    """Porta declarada sempre ativa (gateway compartilhado) fechada e instrumento parado."""
    if not GATEWAY_REPAIR_SCRIPT.is_file():
        return []
    saida: list[Sinal] = []
    for porta, nome in PORTAS_CRITICAS:
        if _porta_aberta(porta):
            continue
        saida.append(
            Sinal(
                grave=True,
                titulo=f"Porta critica {porta} ({nome}) fechada",
                detalhe="Conexao recusada ou expirada nesta sessao. Sem o gateway, as ferramentas compartilhadas somem de todo condutor.",
                acao="Reparar pelo script Repair-SharedMcpGateway.ps1 na raiz multiprojeto.",
            )
        )
    return saida


def _nucleo_pendencia(nome: str) -> str:
    """Nucleo estavel do slug de pendencia, sem a data nem qualificadores de reincidencia.

    `2026-12-05-recorrencia-debugmcp-streamablehttp` e
    `2026-12-14-debugmcp-type-divergente` sao o mesmo defeito voltando no
    espelho; sem tirar data e qualificadores, o detector as contaria separadas.
    """
    tokens = Path(nome).stem.split("-")
    if (
        len(tokens) >= 3
        and len(tokens[0]) == 4
        and tokens[0].isdigit()
        and len(tokens[1]) == 2
        and tokens[1].isdigit()
        and len(tokens[2]) == 2
        and tokens[2].isdigit()
    ):
        tokens = tokens[3:]
    nucleo = "-".join(t for t in tokens if t and t not in _QUALIFICADORES_PENDENCIA)
    return nucleo or "-".join(tokens)


def _data_pendencia(nome: str) -> date | None:
    stem = Path(nome).stem
    if len(stem) >= 10 and stem[4] == "-" and stem[7] == "-":
        try:
            return date.fromisoformat(stem[:10])
        except ValueError:
            return None
    return None


def _dentro_da_janela(nome: str, limite: date) -> bool:
    data_arq = _data_pendencia(nome)
    return data_arq is None or data_arq >= limite


def _estado_pendencia(arquivo: Path) -> str:
    """Primeira palavra do campo `- **Estado:**` no registro, ou vazio."""
    try:
        texto = arquivo.read_text(encoding="utf-8")
    except OSError:
        return ""
    achado = _CAMPO_ESTADO_PENDENCIA.search(texto)
    if not achado:
        return ""
    bruto = achado.group("valor").strip().lstrip("*_`")
    if not bruto:
        return ""
    return bruto.split(",")[0].split()[0].rstrip(".,;:—-").lower()


def _grupo_recorrente_ativo(arquivos: list[Path]) -> bool:
    """Recorrencia ativa: >= limiar na janela e ultimo registro nao encerrou na fonte."""
    if len(arquivos) < LIMIAR_RECORRENCIA_PENDENCIA:
        return False
    return _estado_pendencia(arquivos[-1]) not in _ESTADOS_ENCERRAMENTO_ESTRUTURAL


def _sinais_pendencias(hoje: date | None = None) -> list[Sinal]:
    """Terceira reincidencia do mesmo nucleo no mesmo condutor: sair do espelho para a fonte."""
    if not PENDENCIAS.is_dir():
        return []
    hoje = hoje or date.today()
    limite = hoje - timedelta(days=JANELA_RECORRENCIA_PENDENCIA_DIAS)
    grupos: dict[tuple[str, str], list[Path]] = {}
    try:
        for pasta in sorted(PENDENCIAS.iterdir()):
            if not pasta.is_dir():
                continue
            for arquivo in sorted(pasta.glob("*.md")):
                if not _dentro_da_janela(arquivo.name, limite):
                    continue
                grupos.setdefault((pasta.name, _nucleo_pendencia(arquivo.name)), []).append(arquivo)
    except OSError as erro:
        return [
            Sinal(
                grave=True,
                titulo="Pendencias nao verificadas",
                detalhe=f"Leitura de {PENDENCIAS} falhou: {erro}.",
            )
        ]
    saida: list[Sinal] = []
    for (dono, nucleo), arquivos in sorted(grupos.items()):
        if _grupo_recorrente_ativo(arquivos):
            nomes = [a.name for a in arquivos]
            saida.append(
                Sinal(
                    grave=True,
                    titulo=f"Pendencia recorrente '{nucleo}' em {dono} ({len(nomes)} arquivos)",
                    detalhe=(
                        f"{len(nomes)} arquivos: {', '.join(nomes)}. "
                        "A mesma correcao voltou no destino; reabrir arquivo nao encerra a recorrencia."
                    ),
                    acao="Corrigir na fonte geradora do hospedeiro e escalar ao dono do feudo; tratar como missao estrutural.",
                )
            )
    return saida


def _data_do_selo_canario(registro: dict[str, object]) -> date | None:
    """Data do selo canario: `ts` ISO preferido; `t` epoch local como fallback."""
    bruto = registro.get("ts")
    if isinstance(bruto, str) and len(bruto) >= 10:
        try:
            return date.fromisoformat(bruto[:10])
        except ValueError:
            pass
    epoch = registro.get("t")
    if isinstance(epoch, (int, float)) and not isinstance(epoch, bool):
        try:
            return datetime.fromtimestamp(float(epoch)).date()
        except (OSError, OverflowError, ValueError):
            return None
    return None


def _sinais_canario(hoje: date | None = None) -> list[Sinal]:
    """Ultimo canario verde por bot alem da tolerancia de 9 dias: grave fail-open.

    Arquivo ausente e ausencia de escopo (checkout isolado, mesmo precedente
    de `_sinais_limites`): nenhum sinal. Arquivo presente sem verde provavel
    por bot e sinal grave -- nunca-verde tambem e idade infinita. Linha
    corrompida ou arquivo ilegivel falha aberto como sinal grave unico.
    Selos de despacho comuns (`request_id/t/eta_s`, sem `kind`) sao ignorados.
    """
    if not CANARY_STAMPS.is_file():
        return []
    hoje = hoje or date.today()
    try:
        texto = CANARY_STAMPS.read_text(encoding="utf-8", errors="replace")
    except OSError as erro:
        return [
            Sinal(
                grave=True,
                titulo="Canario semanal ILEGIVEL",
                detalhe=f"{_curto(CANARY_STAMPS)} presente mas nao pode ser lido: {erro}.",
                acao="Reparar o ledger data/hm2/orca_dispatch_stamps.jsonl; nao lido nunca e lido como verde.",
            )
        ]
    ultimo_verde: dict[str, date] = {}
    corrompidas = 0
    for linha in texto.splitlines():
        if not linha.strip():
            continue
        try:
            registro = json.loads(linha)
        except (ValueError, TypeError):
            corrompidas += 1
            continue
        if not isinstance(registro, dict):
            corrompidas += 1
            continue
        if registro.get("kind") != "canario" or registro.get("status") != "verde":
            continue
        bot = registro.get("bot")
        data_selo = _data_do_selo_canario(registro)
        if isinstance(bot, str) and data_selo is not None and data_selo > ultimo_verde.get(bot, date.min):
            ultimo_verde[bot] = data_selo
    saida: list[Sinal] = []
    if corrompidas:
        saida.append(
            Sinal(
                grave=True,
                titulo=f"Canario semanal com {corrompidas} linha(s) ILEGIVEL(is)",
                detalhe=(
                    f"{_curto(CANARY_STAMPS)} tem linhas que nao parseiam como JSON. "
                    "A idade calculada ignora essas linhas; o arquivo rasgado nao prova verde."
                ),
                acao="Inspecionar as linhas corrompidas do ledger; append interrompido nao e backfill.",
            )
        )
    for bot in CANARY_BOTS:
        verde = ultimo_verde.get(bot)
        if verde is None:
            saida.append(
                Sinal(
                    grave=True,
                    titulo=f"Canario semanal sem verde em {bot}",
                    detalhe=(
                        f"Nenhum selo canario verde de {bot} em {_curto(CANARY_STAMPS)}. "
                        f"A tolerancia e {TOLERANCIA_CANARIO_DIAS} dias para a cadencia semanal; "
                        "nunca-verde e idade infinita, nao ausencia de escopo."
                    ),
                    acao=(
                        "Rodar a sonda real atras da flag explicita apos o gate M3 "
                        "(Virtus/Sentinela/Ars); pin pago ou model not found e vermelho sem sonda paga."
                    ),
                )
            )
            continue
        dias = (hoje - verde).days
        if dias > TOLERANCIA_CANARIO_DIAS:
            saida.append(
                Sinal(
                    grave=True,
                    titulo=f"Canario semanal de {bot} sem verde ha {dias} dia(s)",
                    detalhe=(
                        f"Ultimo canario verde de {bot} em {verde}; tolerancia de "
                        f"{TOLERANCIA_CANARIO_DIAS} dias excedida. Bot com pin invalido so e "
                        "descoberto quando um job real falha -- e este o sinal que converte isso em numero."
                    ),
                    acao=(
                        "Rodar a sonda real atras da flag explicita apos o gate M3 "
                        "(Virtus/Sentinela/Ars); pin pago ou model not found e vermelho sem sonda paga."
                    ),
                )
            )
    return saida


def _sinais_extras(hoje: date | None = None) -> list[Sinal]:
    """Tudo que o detector le fora do lastro: tarefas, tetos, portas, pendencias e canario."""
    return (
        _sinais_de_tarefas() + _sinais_limites() + _sinais_portas() + _sinais_pendencias(hoje) + _sinais_canario(hoje)
    )


def coletar(hoje: date | None = None) -> list[Sinal]:
    """Le o que os instrumentos ja gravaram e devolve o que esta silenciosamente parado."""
    hoje = hoje or date.today()
    sinais: list[Sinal] = []

    diario = _diario_ativo()
    data, lastro = _ultimo_lastro()
    if data is None or lastro is None:
        sinais.append(
            Sinal(
                grave=True,
                titulo="Lastro de calibracao ILEGIVEL ou ausente",
                detalhe=f"Nenhum arquivo valido em {_curto(diario)}.",
                acao="pwsh scripts/ops/New-AgentCalibrationDailyEvidence.ps1",
            )
        )
        return sinais + _sinais_extras(hoje)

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
                detalhe=f"Nenhum AAAA-MM-DD.md em {_curto(diario)}. O lastro existe e ninguem o le.",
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

    return sinais + _sinais_extras(hoje)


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
                            f"consulta de estado indisponivel nesta sessao (COM/schtasks); "
                            f"definicao lida em {_curto(xml)}. "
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


if __name__ == "__main__":
    imprimir()
