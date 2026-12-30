"""Parser unificado e sanitizador Zero-PII para Hand Histories e exports HRC.

Suporta tres familias de entrada no MVP PMev Live Auditor:
- PokerStars (.txt de torneio / SNG / PKO, com ou sem resumo anexado);
- GGPoker (.txt de torneio / bounty);
- HRC (.json nativo ``handdata`` + ``eqmodel``, .json estruturado de spot/lote,
  ou export textual estruturado).

Regra de ouro (heranca de ``engine/pmev_hh_canon.py``):
- "Field completo e medido, nunca presumido." Uma mao so recebe o selo
  ``EXACT_ICM_STATE`` quando a soma dos stacks verifica o field completo e os
  premios correspondentes sao conhecidos. Mesas parciais sem vetor global de
  stacks recebem ``PARTIAL_FIELD_ESTIMATE`` com ``payouts = ()`` e nunca sao
  apresentadas como estado ICM exato.
- Zero PII persistido: nomes de tela sao substituidos imediatamente em memoria
  por ``Hero`` e ``Villain_1..N``. O dicionario efemero de nomes e descartado
  ao fim da chamada; nenhum nome, ID de conta ou texto bruto entra no retorno
  nem em logs.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from enum import StrEnum
import hashlib
import json
import math
import re
from typing import Any, Final

from engine.pmev_hh_canon import CanonicalStructure, load_structures, remaining_payouts

MAX_PAYLOAD_BYTES: Final[int] = 5 * 1024 * 1024  # 5 MiB
MAX_HANDS_PER_BATCH: Final[int] = 2000

__all__ = [
    "MAX_HANDS_PER_BATCH",
    "MAX_PAYLOAD_BYTES",
    "IcmRegimeSeal",
    "ParsedBatchResult",
    "SanitizedHandRecord",
    "SourceFormat",
    "parse_hh_batch",
    "sanitize_hh_text",
]


class IcmRegimeSeal(StrEnum):
    """Classificacao estrita de elegibilidade para calculo ICM."""

    EXACT_ICM_STATE = "EXACT_ICM_STATE"
    EXACT_FIELD_CLUSTER_N10 = "EXACT_FIELD_CLUSTER_N10"
    ASSUMED_PAYOUT_SCENARIO = "ASSUMED_PAYOUT_SCENARIO"
    PARTIAL_FIELD_ESTIMATE = "PARTIAL_FIELD_ESTIMATE"


class SourceFormat(StrEnum):
    """Familias suportadas pelo Live Auditor MVP."""

    POKERSTARS = "pokerstars"
    GGPOKER = "ggpoker"
    HRC = "hrc"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class SanitizedHandRecord:
    """Registro estrutural sanitizado (Zero-PII) pronto para auditoria causal."""

    hand_index: int
    source_format: SourceFormat
    regime_seal: IcmRegimeSeal
    exclusion_reason: str | None
    structure_id: str | None
    buyin_usd: float
    is_pko: bool
    small_blind: float
    big_blind: float
    ante: float
    table_max: int
    button_idx: int
    stacks: tuple[float, ...]
    table_player_count: int
    seat_labels: tuple[str, ...]
    hero_idx: int
    primary_villain_idx: int
    hero_position: str
    villain_position: str
    payouts: tuple[float, ...]
    bounties: tuple[float, ...]
    hero_cards: str | None
    board: str
    street: str
    active_players_in_pot: int
    pot_chips: float
    bet_to_call_chips: float
    hero_invested_chips: float
    hero_action: str
    hrc_declared_equity: float | None = None


@dataclass(frozen=True, slots=True)
class ParsedBatchResult:
    """Saida sanitizada de um lote de maos (zero nomes, zero texto bruto)."""

    source_format: SourceFormat
    total_hands_read: int
    sanitized_hands: tuple[SanitizedHandRecord, ...]
    truncated_by_limit: bool
    pii_tokens_redacted: int
    sanitized_fingerprint: str
    out_of_scope_excluded: int = 0
    out_of_scope_reasons: tuple[tuple[str, int], ...] = ()


_ANY_HAND_START_RE: Final[re.Pattern[str]] = re.compile(
    r"^(?:PokerStars (?:Hand|Game) #|Poker Hand #|GGPoker Hand #)",
)
_HAND_SPLIT_RE: Final[re.Pattern[str]] = re.compile(
    r"(?=^(?:PokerStars (?:Hand|Game) #|Poker Hand #|GGPoker Hand #))",
    re.MULTILINE,
)
_PS_HEADER_RE: Final[re.Pattern[str]] = re.compile(
    r"^PokerStars (?:Hand|Game) #(?P<hand_id>\d+):\s*Tournament #(?P<tourney>\d+),\s*"
    r"(?P<buyin>[^,\s]+(?:\+[^,\s]+)*)\s*(?:USD\s+|EUR\s+|GBP\s+)?"
    r"(?P<rest>[^\n]*)",
    re.MULTILINE,
)
_GG_HEADER_RE: Final[re.Pattern[str]] = re.compile(
    r"^(?:Poker Hand|GGPoker Hand) #(?P<hand_id>[\w-]+):\s*Tournament #(?P<tourney>[\w-]+),\s*"
    r"(?P<rest>[^\n]*)",
    re.MULTILINE,
)
_BLINDS_RE: Final[re.Pattern[str]] = re.compile(r"\((?:[$€£]?)([\d,]+(?:\.\d+)?)/(?:[$€£]?)([\d,]+(?:\.\d+)?)\)")
_TABLE_RE: Final[re.Pattern[str]] = re.compile(
    r"^Table ['\"](?P<table>[^'\"]+)['\"]\s+(?P<max>\d+)-max(?:\s+Seat #(?P<btn>\d+) is the button)?",
    re.MULTILINE,
)
_SEAT_RE: Final[re.Pattern[str]] = re.compile(
    r"^Seat (?P<seat>\d+):\s*(?P<name>.+?)\s+\((?:[$€£]?)(?P<chips>[\d,]+(?:\.\d+)?)"
    r"(?:\s+in chips)?(?:,\s*(?:[$€£]?)(?P<bounty>[\d,]+(?:\.\d+)?)\s*bounty)?\)",
    re.MULTILINE,
)
_DEALT_TO_RE: Final[re.Pattern[str]] = re.compile(
    r"^Dealt to (?P<name>.+?)\s+\[(?P<cards>[2-9TJQKAshdc ]{4,6})\][ \t]*$",
    re.MULTILINE,
)
_ANTE_RE: Final[re.Pattern[str]] = re.compile(r":\s*posts (?:the )?ante (?:[$€£]?)([\d,]+(?:\.\d+)?)")
_SB_RE: Final[re.Pattern[str]] = re.compile(r":\s*posts small blind (?:[$€£]?)([\d,]+(?:\.\d+)?)")
_BB_RE: Final[re.Pattern[str]] = re.compile(r":\s*posts big blind (?:[$€£]?)([\d,]+(?:\.\d+)?)")
_TOTAL_POT_RE: Final[re.Pattern[str]] = re.compile(r"^Total pot (?:[$€£]?)([\d,]+(?:\.\d+)?)", re.MULTILINE)
_BUYIN_NUM_RE: Final[re.Pattern[str]] = re.compile(r"[$€£]?(\d+(?:\.\d+)?)")
_PKO_TAG_RE: Final[re.Pattern[str]] = re.compile(r"\b(?:bounty|pko|knockout)\b", re.IGNORECASE)
_MYSTERY_BOUNTY_RE: Final[re.Pattern[str]] = re.compile(
    r"(?:^|[^a-z0-9])mystery(?:[\s_-]+bounty)?(?=$|[^a-z0-9])",
    re.IGNORECASE,
)
_BB_ANTE_HEADER_RE: Final[re.Pattern[str]] = re.compile(
    r"\b(?:bb[\s_-]*ante|big[\s_-]+blind[\s_-]+ante)\b",
    re.IGNORECASE,
)
_BB_ANTE_POST_RE: Final[re.Pattern[str]] = re.compile(
    r":\s*posts\s+(?:the\s+)?(?:big\s+blind|bb)\s+ante\b",
    re.IGNORECASE,
)
_NLHE_GAME_RE: Final[re.Pattern[str]] = re.compile(
    r"\b(?:hold'?em\s+no\s+limit|no\s+limit\s+(?:texas\s+)?hold'?em)\b",
    re.IGNORECASE,
)
_OUTLIER_HEADER_RE: Final[re.Pattern[str]] = re.compile(
    r"(?:(?<![a-z0-9])6\+(?![a-z0-9])|\b(?:zoom\s+tournament|match\s+round|shootout|spin\s*&\s*go|spin\s+and\s+go|jackpot|"
    r"hyper[\s-]*lottery|all[\s-]*in\s+or\s+fold|aof|battle\s+royale|flip\s*&\s*go|flip\s+and\s+go|"
    r"short\s*deck|omaha|plo\d*|pot\s+limit|fixed\s+limit|stud|razz|draw|horse|8[\s-]*game|"
    r"mixed|badugi|courchevel|showtime|tempest|fusion|swap\s+hold'?em|split\s+hold'?em)\b)",
    re.IGNORECASE,
)
_HRC_NON_NLHE_RE: Final[re.Pattern[str]] = re.compile(
    r"(?:(?<![a-z0-9])6\+(?![a-z0-9])|\b(?:omaha|plo\d*|short[\s_-]*deck|cash|ring|spin(?:_?and_?go)?|shootout|zoom|aof|"
    r"all[\s_-]*in[\s_-]*or[\s_-]*fold|stud|razz|draw|horse|mixed|fixed[\s_-]*limit|pot[\s_-]*limit|"
    r"limit[\s_-]*hold|match[\s_-]*round)\b)",
    re.IGNORECASE,
)
_HRC_BB_ANTE_RE: Final[re.Pattern[str]] = re.compile(
    r"\b(?:bb|bb[\s_-]*ante|big[\s_-]*blind(?:[\s_-]*ante)?|bigblind)\b",
    re.IGNORECASE,
)
_DEALT_ANY_CARDS_RE: Final[re.Pattern[str]] = re.compile(r"^Dealt to .+\[([^\]]+)\][ \t]*$", re.MULTILINE)
_SUMMARY_HEADER_RE: Final[re.Pattern[str]] = re.compile(
    r"^(?:PokerStars|GGPoker)?\s*Tournament #(?P<tourney>[\w-]+)[^\n]*",
    re.MULTILINE,
)
_SUMMARY_POOL_RE: Final[re.Pattern[str]] = re.compile(
    r"^Total Prize Pool:\s*(?:[$€£]?)([\d,]+(?:\.\d+)?)",
    re.MULTILINE,
)
_SUMMARY_CHIPS_RE: Final[re.Pattern[str]] = re.compile(
    r"^Total Chips:\s*([\d,]+(?:\.\d+)?)",
    re.MULTILINE,
)
_SUMMARY_PAID_RE: Final[re.Pattern[str]] = re.compile(
    r"^[ \t]*(\d+):\s*[^,\r\n]+,\s*[$€£]([\d,]+(?:\.\d+)?)(?:\s+(?:USD|EUR|GBP))?(?:\s+\([\d.]+%\))?$",
    re.MULTILINE,
)
_SUMMARY_ENTRY_NAME_RE: Final[re.Pattern[str]] = re.compile(
    r"^([ \t]*\d+:\s*)([^,\r\n]+)(,.*)$",
    re.MULTILINE,
)
_CHAT_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^[^\r\n:]+said,\s*\".*\"[ \t]*$", re.MULTILINE)
_BOARD_LINE_RE: Final[re.Pattern[str]] = re.compile(r"\[([2-9TJQKAshdc ]+)\]")
_SAFE_LABEL_RE: Final[re.Pattern[str]] = re.compile(r"^(?:Hero|Villain_\d+)$")
_POSITION_NAMES: Final[dict[int, tuple[str, ...]]] = {
    2: ("BTN", "BB"),
    3: ("BTN", "SB", "BB"),
    4: ("BTN", "SB", "BB", "CO"),
    5: ("BTN", "SB", "BB", "UTG", "CO"),
    6: ("BTN", "SB", "BB", "UTG", "HJ", "CO"),
    7: ("BTN", "SB", "BB", "UTG", "MP", "HJ", "CO"),
    8: ("BTN", "SB", "BB", "UTG", "UTG", "MP", "HJ", "CO"),
    9: ("BTN", "SB", "BB", "UTG", "UTG", "MP", "MP", "HJ", "CO"),
}
_VALID_POSITIONS: Final[frozenset[str]] = frozenset({"BTN", "SB", "BB", "UTG", "MP", "HJ", "CO"})
_VALID_ACTIONS: Final[frozenset[str]] = frozenset({"FOLD", "CALL", "RAISE_SHOVE"})
_VALID_STREETS: Final[frozenset[str]] = frozenset({"preflop", "flop", "turn", "river"})

_UNSUPPORTED_MSG: Final[str] = (
    "Formato nao suportado: envie Hand History PokerStars (.txt), GGPoker (.txt) ou export HRC (.json/.txt)."
)
_PAYLOAD_LIMIT_MSG: Final[str] = "Payload excede o limite maximo de 5 MB."

_CANONICAL_STRUCTURES_CACHE: list[CanonicalStructure] | None = None


def _get_canonical_structures() -> list[CanonicalStructure]:
    global _CANONICAL_STRUCTURES_CACHE  # noqa: PLW0603
    if _CANONICAL_STRUCTURES_CACHE is None:
        _CANONICAL_STRUCTURES_CACHE = list(load_structures().values())
    return _CANONICAL_STRUCTURES_CACHE


def _parse_amount(token: str) -> float:
    cleaned = token.replace(",", "").strip()
    if not cleaned:
        raise ValueError("Valor numerico vazio.")
    val = float(cleaned)
    if not math.isfinite(val) or val < 0.0:
        raise ValueError("Valor numerico invalido.")
    return val


def _parse_buyin_usd(raw_buyin: str, is_pko: bool) -> float:
    nums = [float(m.group(1)) for m in _BUYIN_NUM_RE.finditer(raw_buyin)]
    if not nums:
        return 10.0
    total = sum(nums)
    if is_pko and len(nums) >= 2:
        return max(0.5, total)
    return max(0.5, total)


def _position_for_seat(seat_idx: int, button_idx: int, n_players: int) -> str:
    if n_players <= 0:
        return "BTN"
    if n_players == 2:
        return "BTN" if seat_idx == button_idx else "BB"
    offset = (seat_idx - button_idx) % n_players
    if n_players in _POSITION_NAMES:
        return _POSITION_NAMES[n_players][offset]
    if offset == 0:
        return "BTN"
    if offset == 1:
        return "SB"
    if offset == 2:
        return "BB"
    if offset == n_players - 1:
        return "CO"
    if offset == n_players - 2:
        return "HJ"
    return "MP"


def _normalize_cards(raw_cards: str | None) -> str | None:
    if not raw_cards:
        return None
    compact = re.sub(r"\s+", "", raw_cards.strip())
    if len(compact) < 4 or len(compact) % 2 != 0:
        return None
    out: list[str] = []
    for idx in range(0, len(compact), 2):
        rank = compact[idx].upper()
        suit = compact[idx + 1].lower()
        if rank not in "23456789TJQKA" or suit not in "shdc":
            return None
        out.append(rank + suit)
    return "".join(out)


def _sanitize_block_names(block: str, name_map: dict[str, str]) -> str:
    sanitized = _CHAT_LINE_RE.sub("[chat redacted]", block)
    # Remove linhas de resumo contendo nome e pais.
    sanitized = _SUMMARY_ENTRY_NAME_RE.sub(r"\1Redacted\3", sanitized)
    # Substitui identificadores proprietarios de mao/torneio.
    sanitized = re.sub(r"(Hand #|Game #)[\w-]+", r"\1REDACTED", sanitized)
    sanitized = re.sub(r"(Tournament #)[\w-]+", r"\1REDACTED", sanitized)
    # Ordena do maior para o menor para evitar substituicao parcial de prefixos.
    for raw_name in sorted(name_map, key=len, reverse=True):
        if raw_name:
            sanitized = sanitized.replace(raw_name, name_map[raw_name])
    return sanitized


def _build_name_map(
    seat_matches: list[re.Match[str]],
    hero_raw_name: str | None,
) -> tuple[dict[str, str], tuple[str, ...], int]:
    name_map: dict[str, str] = {}
    labels: list[str] = []
    villain_counter = 0
    for match in seat_matches:
        raw_name = match.group("name").strip()
        is_hero = (hero_raw_name is not None and raw_name == hero_raw_name) or (
            hero_raw_name is None and raw_name.lower() == "hero"
        )
        if raw_name in name_map:
            labels.append(name_map[raw_name])
            continue
        if is_hero:
            label = "Hero"
        else:
            villain_counter += 1
            label = f"Villain_{villain_counter}"
        name_map[raw_name] = label
        labels.append(label)
    # Se nenhum assento foi marcado como Hero (ex.: mao observada), promove o primeiro a Hero.
    if "Hero" not in labels and labels:
        first_raw = seat_matches[0].group("name").strip()
        name_map[first_raw] = "Hero"
        labels[0] = "Hero"
    # Conta tokens reais distintos que foram substituidos.
    redacted_count = sum(1 for raw in name_map if not _SAFE_LABEL_RE.fullmatch(raw))
    return name_map, tuple(labels), redacted_count


@dataclass(frozen=True, slots=True)
class _TournamentSummary:
    tournament_id: str | None
    total_prize_pool: float | None
    declared_total_chips: float | None
    full_prizes: tuple[float, ...]
    summary_header: str | None = None


def _extract_tournament_summary(text: str) -> _TournamentSummary | None:
    hdr = _SUMMARY_HEADER_RE.search(text)
    if hdr is None:
        return None
    tail = text[hdr.start() :]
    pool_m = _SUMMARY_POOL_RE.search(tail)
    chips_m = _SUMMARY_CHIPS_RE.search(tail)
    paid_matches = list(_SUMMARY_PAID_RE.finditer(tail))
    positions = [int(m.group(1)) for m in paid_matches]
    prizes = tuple(_parse_amount(m.group(2)) for m in paid_matches)
    pool_val = _parse_amount(pool_m.group(1)) if pool_m else None
    chips_val = _parse_amount(chips_m.group(1)) if chips_m else None
    if pool_val is not None and prizes:
        is_contiguous = positions == list(range(1, len(positions) + 1))
        if not is_contiguous or abs(sum(prizes) - pool_val) > max(0.05, 0.005 * pool_val):
            prizes = ()
    return _TournamentSummary(
        tournament_id=hdr.group("tourney"),
        total_prize_pool=pool_val,
        declared_total_chips=chips_val,
        full_prizes=prizes,
        summary_header=hdr.group(0),
    )


_SCOPE_REASON_LABELS: Final[dict[str, str]] = {
    "unsupported_mystery_bounty": "Mystery Bounty",
    "unsupported_bb_ante": "BB-ante",
    "unsupported_non_nlhe_mtt": "fora de NLHE MTT / outlier",
}


def _build_scope_error_msg(counts: Counter[str]) -> str:
    parts = [f"{_SCOPE_REASON_LABELS.get(k, k)} ({v})" for k, v in sorted(counts.items()) if v > 0]
    detail = ", ".join(parts) if parts else "fora de escopo"
    return f"Escopo atual aceita apenas Texas Hold'em No Limit MTT (sem Mystery Bounty e sem BB-ante). Bloqueado: {detail}."


def _classify_text_scope_violation(block: str, summary_header: str | None) -> str | None:
    first_line = block.split("\n", 1)[0]
    if _MYSTERY_BOUNTY_RE.search(first_line) or (summary_header and _MYSTERY_BOUNTY_RE.search(summary_header)):
        return "unsupported_mystery_bounty"
    pre_cards = block.split("*** HOLE CARDS ***", 1)[0]
    if _BB_ANTE_HEADER_RE.search(first_line) or _BB_ANTE_POST_RE.search(pre_cards):
        return "unsupported_bb_ante"
    if not _PS_HEADER_RE.match(first_line) and not _GG_HEADER_RE.match(first_line):
        return "unsupported_non_nlhe_mtt"
    if _OUTLIER_HEADER_RE.search(first_line) or not _NLHE_GAME_RE.search(first_line):
        return "unsupported_non_nlhe_mtt"
    return None


def _classify_hrc_scope_violation(obj: dict[str, Any]) -> str | None:
    handdata = obj.get("handdata") if isinstance(obj.get("handdata"), dict) else {}
    eqmodel = obj.get("eqmodel") if isinstance(obj.get("eqmodel"), dict) else {}
    structure = eqmodel.get("structure") if isinstance(eqmodel.get("structure"), dict) else {}

    meta_strings = [
        v
        for v in (
            obj.get("format"),
            obj.get("game"),
            obj.get("variant"),
            obj.get("game_type"),
            obj.get("tournament_type"),
            obj.get("bounty_type"),
            handdata.get("game"),
            handdata.get("variant"),
            eqmodel.get("id"),
            eqmodel.get("bountyType"),
            structure.get("bountyType"),
            structure.get("name"),
        )
        if isinstance(v, str) and v.strip()
    ]
    if any(_MYSTERY_BOUNTY_RE.search(val) for val in meta_strings):
        return "unsupported_mystery_bounty"

    ante_strings = [
        v
        for v in (
            obj.get("ante_type"),
            obj.get("ante_mode"),
            handdata.get("anteType"),
            handdata.get("ante_type"),
            eqmodel.get("anteType"),
        )
        if isinstance(v, str) and v.strip()
    ]
    if (
        obj.get("bb_ante") is True
        or handdata.get("bb_ante") is True
        or any(_HRC_BB_ANTE_RE.search(val) for val in ante_strings)
    ):
        return "unsupported_bb_ante"

    if any(_HRC_NON_NLHE_RE.search(val) for val in meta_strings):
        return "unsupported_non_nlhe_mtt"

    raw_cards = obj.get("hero_cards")
    if isinstance(raw_cards, str) and raw_cards.strip():
        compact_cards = re.sub(r"\s+", "", raw_cards.strip())
        if len(compact_cards) != 4:
            return "unsupported_non_nlhe_mtt"

    return None


def _match_canonical(buyin: str, table_max: int) -> CanonicalStructure | None:
    for st in _get_canonical_structures():
        if st.buyin == buyin and st.table_max == table_max:
            return st
    return None


def _resolve_text_regime(
    source_format: SourceFormat,
    buyin_token: str,
    table_max: int,
    stacks: tuple[float, ...],
    tourney_id: str | None,
    summary: _TournamentSummary | None,
    pre_cards_text: str,
    is_pko: bool,
) -> tuple[IcmRegimeSeal, str | None, str | None, tuple[float, ...], float]:
    total_stack = sum(stacks)
    n_alive = len(stacks)
    buyin_usd = _parse_buyin_usd(buyin_token, is_pko)

    # 1. Resumo completo anexado (PS ou GG) com total_chips e payouts fechando.
    if (
        summary is not None
        and summary.full_prizes
        and summary.declared_total_chips is not None
        and (summary.tournament_id is None or tourney_id is None or summary.tournament_id == tourney_id)
    ):
        tol = max(1.0, 0.005 * summary.declared_total_chips)
        if abs(total_stack - summary.declared_total_chips) <= tol and n_alive >= 2:
            return (
                IcmRegimeSeal.EXACT_ICM_STATE,
                None,
                "summary-complete",
                summary.full_prizes[:n_alive],
                buyin_usd,
            )

    # 2. Metadado explicito de field completo em linha (ex.: Total Chips + Payouts).
    inline_chips_m = re.search(r"Total Chips:\s*([\d,]+(?:\.\d+)?)", pre_cards_text, re.IGNORECASE)
    inline_payouts_m = re.search(r"Payouts:\s*\[([^\]]+)\]", pre_cards_text, re.IGNORECASE)
    if inline_chips_m and inline_payouts_m and n_alive >= 2:
        declared = _parse_amount(inline_chips_m.group(1))
        parsed_payouts = tuple(_parse_amount(p) for p in inline_payouts_m.group(1).split(",") if p.strip())
        tol = max(1.0, 0.005 * declared)
        if parsed_payouts and abs(total_stack - declared) <= tol:
            return (
                IcmRegimeSeal.EXACT_ICM_STATE,
                None,
                "inline-complete-field",
                parsed_payouts[:n_alive],
                buyin_usd,
            )

    # 3. Familia canonica medida (PokerStars — data/pmev_canonical_structures.json).
    if source_format == SourceFormat.POKERSTARS and buyin_token:
        st = _match_canonical(buyin_token, table_max)
        if st is not None:
            tol = max(1.0, 0.001 * st.total_chips)
            if abs(total_stack - st.total_chips) <= tol and n_alive >= 2:
                rem_payouts = remaining_payouts(st, n_alive, st.reference_prize_pool)
                return (
                    IcmRegimeSeal.EXACT_ICM_STATE,
                    None,
                    st.id,
                    rem_payouts,
                    buyin_usd,
                )

    return (
        IcmRegimeSeal.PARTIAL_FIELD_ESTIMATE,
        "incomplete_field_or_payouts",
        None,
        (),
        buyin_usd,
    )


def _extract_street_and_board(post_hole: str) -> tuple[str, str]:
    street = "preflop"
    board = ""
    for tag, name in (("*** FLOP ***", "flop"), ("*** TURN ***", "turn"), ("*** RIVER ***", "river")):
        if tag in post_hole:
            street = name
            seg = post_hole.split(tag, 1)[1].split("***", 1)[0]
            cards_found = _BOARD_LINE_RE.findall(seg)
            normalized = [_normalize_cards(c) for c in cards_found]
            board = "".join(c for c in normalized if c)[:10]
    return street, board


def _extract_hero_action(
    post_hole: str,
    hero_raw_name: str | None,
    stacks: tuple[float, ...],
    hero_idx: int,
    bb: float,
    sb: float,
    ante: float,
) -> tuple[str, float, float, float, int]:
    """Retorna (hero_action, pot_chips, bet_to_call_chips, hero_invested_chips, active_in_pot)."""
    body = post_hole.split("*** SUMMARY ***", 1)[0]
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]

    hero_action = "FOLD"
    hero_invested = ante
    current_bet = bb
    pot_estimate = sb + bb + ante * len(stacks)
    active_actors: set[str] = set()
    folded_actors: set[str] = set()

    for ln in lines:
        if ln.startswith(("***", "Dealt to", "Uncalled bet")):
            continue
        if ":" not in ln:
            continue
        actor, rest = ln.split(":", 1)
        actor = actor.strip()
        action_txt = rest.strip().lower()
        is_hero = hero_raw_name is not None and actor == hero_raw_name

        if action_txt.startswith("folds"):
            folded_actors.add(actor)
            if is_hero:
                hero_action = "FOLD"
        elif action_txt.startswith("calls"):
            active_actors.add(actor)
            amt_m = re.search(r"([\d,]+(?:\.\d+)?)", action_txt)
            amt = _parse_amount(amt_m.group(1)) if amt_m else bb
            pot_estimate += amt
            if is_hero:
                hero_action = "CALL"
                hero_invested += amt
        elif action_txt.startswith(("raises", "bets")):
            active_actors.add(actor)
            to_m = re.search(r"to\s+([\d,]+(?:\.\d+)?)", action_txt)
            amt_m = re.search(r"([\d,]+(?:\.\d+)?)", action_txt)
            amt = _parse_amount(to_m.group(1)) if to_m else (_parse_amount(amt_m.group(1)) if amt_m else bb * 2.0)
            pot_estimate += max(0.0, amt - current_bet) + current_bet * 0.25
            current_bet = max(current_bet, amt)
            if is_hero:
                hero_action = "RAISE_SHOVE"
                hero_invested = max(hero_invested, amt)
        elif action_txt.startswith("checks"):
            active_actors.add(actor)
            if is_hero and hero_action == "FOLD":
                hero_action = "CALL"

    pot_m = _TOTAL_POT_RE.search(post_hole)
    if pot_m:
        parsed_pot = _parse_amount(pot_m.group(1))
        if parsed_pot > 0:
            pot_estimate = parsed_pot

    hero_stack = stacks[hero_idx] if hero_idx < len(stacks) else bb * 10.0
    bet_to_call = min(hero_stack, max(bb * 0.5, current_bet - min(hero_invested, current_bet * 0.5)))
    non_folded = max(2, len(stacks) - len(folded_actors))
    active_in_pot = max(2, min(len(stacks), len(active_actors) if len(active_actors) >= 2 else min(non_folded, 3)))
    return hero_action, max(bb, pot_estimate), max(bb * 0.5, bet_to_call), min(hero_stack, hero_invested), active_in_pot


def _parse_single_text_hand(
    block: str,
    hand_index: int,
    summary: _TournamentSummary | None,
) -> tuple[SanitizedHandRecord, str, int, None] | tuple[None, str, int, str]:
    scope_violation = _classify_text_scope_violation(block, summary.summary_header if summary else None)
    if scope_violation is not None:
        return None, "", 0, scope_violation

    ps_m = _PS_HEADER_RE.search(block)
    gg_m = _GG_HEADER_RE.search(block) if ps_m is None else None
    if ps_m is None and gg_m is None:
        return None, "", 0, "unsupported_non_nlhe_mtt"

    source_format = SourceFormat.POKERSTARS if ps_m is not None else SourceFormat.GGPOKER
    header_m = ps_m if ps_m is not None else gg_m
    assert header_m is not None
    header_rest = header_m.group("rest")
    buyin_token = ps_m.group("buyin") if ps_m is not None else ""
    tourney_id = header_m.group("tourney")

    if not _NLHE_GAME_RE.search(header_rest):
        return None, "", 0, "unsupported_non_nlhe_mtt"

    parts = block.split("*** HOLE CARDS ***", 1)
    pre_cards = parts[0]
    post_hole = parts[1] if len(parts) > 1 else ""

    dealt_any_m = _DEALT_ANY_CARDS_RE.search(post_hole) if post_hole else None
    if dealt_any_m is not None:
        compact_dealt = re.sub(r"\s+", "", dealt_any_m.group(1).strip())
        if len(compact_dealt) != 4:
            return None, "", 0, "unsupported_non_nlhe_mtt"

    table_m = _TABLE_RE.search(pre_cards)
    seat_matches = list(_SEAT_RE.finditer(pre_cards))
    if table_m is None or len(seat_matches) < 2:
        return None, "", 0, "unsupported_non_nlhe_mtt"

    dealt_m = _DEALT_TO_RE.search(post_hole) if post_hole else None
    hero_raw_name = dealt_m.group("name").strip() if dealt_m else None
    hero_cards = _normalize_cards(dealt_m.group("cards")) if dealt_m else None

    name_map, seat_labels, redacted_count = _build_name_map(seat_matches, hero_raw_name)
    stacks_list = [_parse_amount(m.group("chips")) for m in seat_matches]
    seat_nums = [int(m.group("seat")) for m in seat_matches]
    bounties_list = [_parse_amount(m.group("bounty")) if m.group("bounty") else 0.0 for m in seat_matches]
    is_pko = any(b > 0 for b in bounties_list) or bool(_PKO_TAG_RE.search(header_rest + " " + buyin_token))

    # Filtra assentos com stack <= 0 mantendo alinhamento.
    alive_indices = [i for i, s in enumerate(stacks_list) if s > 0.0]
    if len(alive_indices) < 2:
        return None, "", 0, "unsupported_non_nlhe_mtt"
    stacks = tuple(stacks_list[i] for i in alive_indices)
    seat_nums = [seat_nums[i] for i in alive_indices]
    seat_labels = tuple(seat_labels[i] for i in alive_indices)
    bounties = tuple(bounties_list[i] for i in alive_indices)

    table_max = int(table_m.group("max"))
    btn_seat = int(table_m.group("btn")) if table_m.group("btn") else seat_nums[0]
    button_idx = seat_nums.index(btn_seat) if btn_seat in seat_nums else 0
    hero_idx = seat_labels.index("Hero") if "Hero" in seat_labels else 0
    villain_candidates = [i for i in range(len(stacks)) if i != hero_idx]
    primary_villain_idx = max(villain_candidates, key=lambda idx: stacks[idx])

    blinds_m = _BLINDS_RE.search(header_rest)
    sb_m = _SB_RE.search(pre_cards)
    bb_m = _BB_RE.search(pre_cards)
    ante_matches = list(_ANTE_RE.finditer(pre_cards))
    sb = _parse_amount(blinds_m.group(1)) if blinds_m else (_parse_amount(sb_m.group(1)) if sb_m else 0.5)
    bb = _parse_amount(blinds_m.group(2)) if blinds_m else (_parse_amount(bb_m.group(1)) if bb_m else 1.0)
    if bb <= 0.0:
        bb = 1.0
    ante = _parse_amount(ante_matches[0].group(1)) if ante_matches else 0.0
    if len(ante_matches) == 1 and len(stacks) >= 3 and ante >= 0.5 * bb:
        return None, "", 0, "unsupported_bb_ante"

    regime_seal, exclusion_reason, structure_id, payouts, buyin_usd = _resolve_text_regime(
        source_format=source_format,
        buyin_token=buyin_token,
        table_max=table_max,
        stacks=stacks,
        tourney_id=tourney_id,
        summary=summary,
        pre_cards_text=pre_cards,
        is_pko=is_pko,
    )

    street, board = _extract_street_and_board(post_hole)
    hero_action, pot_chips, bet_to_call, hero_invested, active_in_pot = _extract_hero_action(
        post_hole=post_hole,
        hero_raw_name=hero_raw_name if dealt_m else seat_matches[alive_indices[hero_idx]].group("name").strip(),
        stacks=stacks,
        hero_idx=hero_idx,
        bb=bb,
        sb=sb,
        ante=ante,
    )

    record = SanitizedHandRecord(
        hand_index=hand_index,
        source_format=source_format,
        regime_seal=regime_seal,
        exclusion_reason=exclusion_reason,
        structure_id=structure_id,
        buyin_usd=buyin_usd,
        is_pko=is_pko,
        small_blind=sb,
        big_blind=bb,
        ante=ante,
        table_max=table_max,
        button_idx=button_idx,
        stacks=stacks,
        table_player_count=len(stacks),
        seat_labels=seat_labels,
        hero_idx=hero_idx,
        primary_villain_idx=primary_villain_idx,
        hero_position=_position_for_seat(hero_idx, button_idx, len(stacks)),
        villain_position=_position_for_seat(primary_villain_idx, button_idx, len(stacks)),
        payouts=payouts,
        bounties=bounties,
        hero_cards=hero_cards,
        board=board,
        street=street,
        active_players_in_pot=active_in_pot,
        pot_chips=pot_chips,
        bet_to_call_chips=bet_to_call,
        hero_invested_chips=hero_invested,
        hero_action=hero_action,
    )
    sanitized_block = _sanitize_block_names(block, name_map)
    return record, sanitized_block, redacted_count, None


def _parse_hrc_prizes(raw_prizes: Any) -> tuple[float, ...]:
    if isinstance(raw_prizes, list):
        vals = [float(p) for p in raw_prizes if isinstance(p, (int, float)) and not isinstance(p, bool) and p >= 0]
        return tuple(vals)
    if isinstance(raw_prizes, dict):
        items: list[tuple[int, float]] = []
        for k, v in raw_prizes.items():
            try:
                rank = int(str(k))
                val = float(v)
            except (TypeError, ValueError):
                continue
            if math.isfinite(val) and val >= 0:
                items.append((rank, val))
        items.sort(key=lambda pair: pair[0])
        return tuple(val for _, val in items)
    return ()


def _parse_hrc_native_spot(obj: dict[str, Any], hand_index: int) -> tuple[SanitizedHandRecord, int]:
    handdata = obj["handdata"]
    eqmodel = obj["eqmodel"]
    raw_table = [float(s) for s in handdata.get("stacks", [])]
    raw_other = [float(s) for s in eqmodel.get("otherstacks", [])]
    raw_blinds = [float(b) for b in handdata.get("blinds", [1.0, 0.5, 0.0])]
    structure = eqmodel.get("structure", {}) if isinstance(eqmodel.get("structure"), dict) else {}
    declared_chips_raw = structure.get("chips")
    declared_chips = (
        float(declared_chips_raw)
        if isinstance(declared_chips_raw, (int, float)) and not isinstance(declared_chips_raw, bool)
        else None
    )

    # Reconcilia escala x100 usada pelo export nativo do HRC (ex.: 5951000 == 59510.00).
    scale = 1.0
    if declared_chips is not None and raw_table:
        sum_unscaled = sum(raw_table) + sum(raw_other)
        sum_scaled_100 = (sum(raw_table) / 100.0) + sum(raw_other)
        if abs(sum_scaled_100 - declared_chips) < abs(sum_unscaled - declared_chips):
            scale = 100.0

    table_stacks = [s / scale for s in raw_table if s > 0]
    other_stacks = [s for s in raw_other if s > 0]
    all_stacks = (*table_stacks, *other_stacks)
    if len(all_stacks) < 2:
        raise ValueError("Spot HRC invalido: menos de 2 stacks ativos.")

    bb = (raw_blinds[0] / scale) if len(raw_blinds) >= 1 and raw_blinds[0] > 0 else 1.0
    sb = (raw_blinds[1] / scale) if len(raw_blinds) >= 2 and raw_blinds[1] >= 0 else bb * 0.5
    ante = (raw_blinds[2] / scale) if len(raw_blinds) >= 3 and raw_blinds[2] >= 0 else 0.0

    payouts = _parse_hrc_prizes(structure.get("prizes"))
    regime_seal = IcmRegimeSeal.EXACT_ICM_STATE
    exclusion_reason: str | None = None
    if not payouts:
        regime_seal = IcmRegimeSeal.PARTIAL_FIELD_ESTIMATE
        exclusion_reason = "missing_payout_structure"
    elif declared_chips is not None:
        tol = max(1.0, 0.01 * declared_chips)
        if abs(sum(all_stacks) - declared_chips) > tol:
            regime_seal = IcmRegimeSeal.PARTIAL_FIELD_ESTIMATE
            exclusion_reason = "incomplete_field_chip_mismatch"
            payouts = ()
    if regime_seal == IcmRegimeSeal.EXACT_ICM_STATE and len(all_stacks) > 10:
        regime_seal = IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10

    table_count = len(table_stacks)
    seat_labels = tuple("Hero" if i == 0 else f"Villain_{i}" for i in range(len(all_stacks)))
    hero_idx = 0
    villain_idx = 1 if len(all_stacks) > 1 else 0
    bounties_raw = eqmodel.get("bounties") or obj.get("bounties")
    if isinstance(bounties_raw, list) and len(bounties_raw) == len(all_stacks):
        bounties = tuple(max(0.0, float(b)) for b in bounties_raw)
    else:
        bounties = tuple(0.0 for _ in all_stacks)
    is_pko = str(eqmodel.get("id", "")).lower() == "pko" or any(b > 0 for b in bounties)

    raw_action = str(obj.get("hero_action", "CALL")).upper()
    hero_action = raw_action if raw_action in _VALID_ACTIONS else "CALL"
    raw_eq = obj.get("hero_equity")
    hrc_eq = (
        max(0.01, min(0.99, float(raw_eq)))
        if isinstance(raw_eq, (int, float)) and not isinstance(raw_eq, bool)
        else None
    )
    buyin_raw = obj.get("buyin_usd")
    buyin_usd = (
        max(0.5, float(buyin_raw))
        if isinstance(buyin_raw, (int, float)) and not isinstance(buyin_raw, bool)
        else max(1.0, round(sum(payouts) / max(len(all_stacks), 1), 2))
        if payouts
        else 10.0
    )

    record = SanitizedHandRecord(
        hand_index=hand_index,
        source_format=SourceFormat.HRC,
        regime_seal=regime_seal,
        exclusion_reason=exclusion_reason,
        structure_id="hrc-native"
        if regime_seal in (IcmRegimeSeal.EXACT_ICM_STATE, IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10)
        else None,
        buyin_usd=buyin_usd,
        is_pko=is_pko,
        small_blind=sb,
        big_blind=bb,
        ante=ante,
        table_max=max(2, min(9, table_count)),
        button_idx=0,
        stacks=all_stacks,
        table_player_count=table_count,
        seat_labels=seat_labels,
        hero_idx=hero_idx,
        primary_villain_idx=villain_idx,
        hero_position=_position_for_seat(hero_idx, 0, table_count),
        villain_position=_position_for_seat(villain_idx, 0, table_count),
        payouts=payouts[: len(all_stacks)]
        if regime_seal in (IcmRegimeSeal.EXACT_ICM_STATE, IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10)
        else (),
        bounties=bounties,
        hero_cards=_normalize_cards(obj["hero_cards"]) if isinstance(obj.get("hero_cards"), str) else None,
        board=_normalize_cards(str(obj.get("board", ""))) or "",
        street=str(obj.get("street", "preflop")).lower()
        if str(obj.get("street", "preflop")).lower() in _VALID_STREETS
        else "preflop",
        active_players_in_pot=max(2, min(table_count, int(obj.get("active_players", 2)))),
        pot_chips=max(bb, float(obj.get("pot", sb + bb + ante * table_count))),
        bet_to_call_chips=max(bb * 0.5, float(obj.get("bet_to_call", min(all_stacks[hero_idx], bb * 2.5)))),
        hero_invested_chips=max(0.0, float(obj.get("hero_invested", ante + (sb if hero_idx == 1 else 0.0)))),
        hero_action=hero_action,
        hrc_declared_equity=hrc_eq,
    )
    redacted = 1 if obj.get("player_names") or obj.get("account_id") else 0
    return record, redacted


def _parse_hrc_simple_spot(obj: dict[str, Any], hand_index: int) -> tuple[SanitizedHandRecord, int]:
    raw_stacks = obj.get("stacks")
    if not isinstance(raw_stacks, list) or len(raw_stacks) < 2:
        raise ValueError("Spot HRC estruturado requer ao menos 2 stacks.")
    stacks = tuple(float(s) for s in raw_stacks)
    if any(not math.isfinite(s) or s <= 0 for s in stacks):
        raise ValueError("Stacks HRC devem ser finitos e positivos.")

    payouts = _parse_hrc_prizes(obj.get("payouts"))
    declared_chips_raw = obj.get("total_chips")
    declared_chips = (
        float(declared_chips_raw)
        if isinstance(declared_chips_raw, (int, float)) and not isinstance(declared_chips_raw, bool)
        else None
    )

    regime_seal = IcmRegimeSeal.EXACT_ICM_STATE
    exclusion_reason: str | None = None
    if not payouts:
        regime_seal = IcmRegimeSeal.PARTIAL_FIELD_ESTIMATE
        exclusion_reason = "missing_payout_structure"
    elif declared_chips is not None and abs(sum(stacks) - declared_chips) > max(1.0, 0.01 * declared_chips):
        regime_seal = IcmRegimeSeal.PARTIAL_FIELD_ESTIMATE
        exclusion_reason = "incomplete_field_chip_mismatch"
        payouts = ()
    if regime_seal == IcmRegimeSeal.EXACT_ICM_STATE and len(stacks) > 10:
        regime_seal = IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10

    blinds = obj.get("blinds")
    if isinstance(blinds, list) and len(blinds) >= 2:
        sb = float(blinds[0])
        bb = float(blinds[1])
        ante = float(blinds[2]) if len(blinds) >= 3 else 0.0
    else:
        sb = float(obj.get("sb", 0.5))
        bb = float(obj.get("bb", 1.0))
        ante = float(obj.get("ante", 0.0))
    if bb <= 0.0:
        bb = 1.0

    n = len(stacks)
    hero_idx = int(obj.get("hero_idx", 0))
    hero_idx = max(0, min(n - 1, hero_idx))
    villain_idx = int(obj.get("villain_idx", 1 if hero_idx == 0 else 0))
    if villain_idx == hero_idx or not (0 <= villain_idx < n):
        villain_idx = (hero_idx + 1) % n
    button_idx = int(obj.get("button_idx", 0)) % n

    # Qualquer lista de nomes recebida e descartada imediatamente e contabilizada como redigida.
    redacted = 0
    if isinstance(obj.get("player_names"), list):
        redacted += sum(1 for nm in obj["player_names"] if isinstance(nm, str) and not _SAFE_LABEL_RE.fullmatch(nm))
    if isinstance(obj.get("players"), list):
        redacted += len(obj["players"])
    for pii_key in ("account_id", "player_id", "nick", "screen_name"):
        if pii_key in obj:
            redacted += 1

    villain_num = 0
    labels: list[str] = []
    for idx in range(n):
        if idx == hero_idx:
            labels.append("Hero")
        else:
            villain_num += 1
            labels.append(f"Villain_{villain_num}")

    bounties_raw = obj.get("bounties")
    if isinstance(bounties_raw, list) and len(bounties_raw) == n:
        bounties = tuple(max(0.0, float(b)) for b in bounties_raw)
    else:
        bounties = tuple(0.0 for _ in range(n))
    is_pko = bool(obj.get("is_pko")) or any(b > 0 for b in bounties)

    hero_pos_raw = str(obj.get("hero_position", "")).upper()
    villain_pos_raw = str(obj.get("villain_position", "")).upper()
    hero_pos = hero_pos_raw if hero_pos_raw in _VALID_POSITIONS else _position_for_seat(hero_idx, button_idx, n)
    villain_pos = (
        villain_pos_raw if villain_pos_raw in _VALID_POSITIONS else _position_for_seat(villain_idx, button_idx, n)
    )

    raw_action = str(obj.get("hero_action", "CALL")).upper()
    hero_action = raw_action if raw_action in _VALID_ACTIONS else "CALL"
    raw_eq = obj.get("hero_equity")
    hrc_eq = (
        max(0.01, min(0.99, float(raw_eq)))
        if isinstance(raw_eq, (int, float)) and not isinstance(raw_eq, bool)
        else None
    )
    buyin_raw = obj.get("buyin_usd")
    buyin_usd = (
        max(0.5, float(buyin_raw))
        if isinstance(buyin_raw, (int, float)) and not isinstance(buyin_raw, bool)
        else max(1.0, round(sum(payouts) / max(n, 1), 2))
        if payouts
        else 10.0
    )

    record = SanitizedHandRecord(
        hand_index=hand_index,
        source_format=SourceFormat.HRC,
        regime_seal=regime_seal,
        exclusion_reason=exclusion_reason,
        structure_id="hrc-explicit"
        if regime_seal in (IcmRegimeSeal.EXACT_ICM_STATE, IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10)
        else None,
        buyin_usd=buyin_usd,
        is_pko=is_pko,
        small_blind=sb,
        big_blind=bb,
        ante=ante,
        table_max=max(2, min(9, n)),
        button_idx=button_idx,
        stacks=stacks,
        table_player_count=n,
        seat_labels=tuple(labels),
        hero_idx=hero_idx,
        primary_villain_idx=villain_idx,
        hero_position=hero_pos,
        villain_position=villain_pos,
        payouts=payouts[:n]
        if regime_seal in (IcmRegimeSeal.EXACT_ICM_STATE, IcmRegimeSeal.EXACT_FIELD_CLUSTER_N10)
        else (),
        bounties=bounties,
        hero_cards=_normalize_cards(obj["hero_cards"]) if isinstance(obj.get("hero_cards"), str) else None,
        board=_normalize_cards(str(obj.get("board", ""))) or "",
        street=str(obj.get("street", "preflop")).lower()
        if str(obj.get("street", "preflop")).lower() in _VALID_STREETS
        else "preflop",
        active_players_in_pot=max(2, min(n, int(obj.get("active_players", 2)))),
        pot_chips=max(bb, float(obj.get("pot", sb + bb + ante * n))),
        bet_to_call_chips=max(bb * 0.5, float(obj.get("bet_to_call", min(stacks[hero_idx], bb * 2.5)))),
        hero_invested_chips=max(0.0, float(obj.get("hero_invested", ante))),
        hero_action=hero_action,
        hrc_declared_equity=hrc_eq,
    )
    return record, redacted


def _parse_hrc_json_batch(raw_text: str, max_hands: int) -> ParsedBatchResult:
    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(_UNSUPPORTED_MSG) from exc

    if isinstance(parsed, dict) and isinstance(parsed.get("spots"), list):
        items = parsed["spots"]
    elif isinstance(parsed, list):
        items = parsed
    elif isinstance(parsed, dict):
        items = [parsed]
    else:
        raise ValueError(_UNSUPPORTED_MSG)

    records: list[SanitizedHandRecord] = []
    out_of_scope_counts: Counter[str] = Counter()
    total_redacted = 0
    total_read = len(items)
    truncated = total_read > max_hands

    for item in items[:max_hands]:
        if not isinstance(item, dict):
            raise ValueError(_UNSUPPORTED_MSG)
        scope_violation = _classify_hrc_scope_violation(item)
        if scope_violation is not None:
            out_of_scope_counts[scope_violation] += 1
            continue
        next_idx = len(records) + 1
        if "handdata" in item and "eqmodel" in item:
            rec, redacted = _parse_hrc_native_spot(item, next_idx)
        elif "stacks" in item:
            rec, redacted = _parse_hrc_simple_spot(item, next_idx)
        else:
            raise ValueError(_UNSUPPORTED_MSG)
        records.append(rec)
        total_redacted += redacted

    if not records:
        if sum(out_of_scope_counts.values()) > 0:
            raise ValueError(_build_scope_error_msg(out_of_scope_counts))
        raise ValueError(_UNSUPPORTED_MSG)

    fp = _fingerprint_records(records)
    return ParsedBatchResult(
        source_format=SourceFormat.HRC,
        total_hands_read=total_read,
        sanitized_hands=tuple(records),
        truncated_by_limit=truncated,
        pii_tokens_redacted=total_redacted,
        sanitized_fingerprint=fp,
        out_of_scope_excluded=sum(out_of_scope_counts.values()),
        out_of_scope_reasons=tuple(sorted(out_of_scope_counts.items())),
    )


def _parse_hrc_text_batch(raw_text: str, max_hands: int) -> ParsedBatchResult:
    blocks = [b.strip() for b in re.split(r"\n\s*---+\s*\n", raw_text) if b.strip()]
    records: list[SanitizedHandRecord] = []
    redacted = 0
    for idx, block in enumerate(blocks[:max_hands], start=1):
        stacks_m = re.search(r"Stacks:\s*\[?([0-9.,\s]+)\]?", block, re.IGNORECASE)
        payouts_m = re.search(r"Payouts:\s*\[?([0-9.,\s]+)\]?", block, re.IGNORECASE)
        if stacks_m is None:
            continue
        stacks = [_parse_amount(x) for x in stacks_m.group(1).split(",") if x.strip()]
        payouts = [_parse_amount(x) for x in payouts_m.group(1).split(",") if x.strip()] if payouts_m else []
        blinds_m = re.search(r"Blinds:\s*([\d.]+)\s*/\s*([\d.]+)(?:\s*/\s*([\d.]+))?", block, re.IGNORECASE)
        action_m = re.search(r"Action:\s*(FOLD|CALL|RAISE_SHOVE|SHOVE|PUSH|RAISE)", block, re.IGNORECASE)
        cards_m = re.search(r"Hero(?:Cards)?:\s*([2-9TJQKAshdc ]{4,5})", block, re.IGNORECASE)
        eq_m = re.search(r"Equity:\s*([\d.]+)", block, re.IGNORECASE)
        pot_m = re.search(r"Pot:\s*([\d.]+)", block, re.IGNORECASE)
        call_m = re.search(r"(?:ToCall|Call):\s*([\d.]+)", block, re.IGNORECASE)
        raw_act = action_m.group(1).upper() if action_m else "CALL"
        norm_act = "RAISE_SHOVE" if raw_act in {"SHOVE", "PUSH", "RAISE"} else raw_act
        spot: dict[str, Any] = {
            "stacks": stacks,
            "payouts": payouts,
            "sb": float(blinds_m.group(1)) if blinds_m else 0.5,
            "bb": float(blinds_m.group(2)) if blinds_m else 1.0,
            "ante": float(blinds_m.group(3)) if blinds_m and blinds_m.group(3) else 0.0,
            "hero_action": norm_act,
        }
        if cards_m:
            spot["hero_cards"] = cards_m.group(1).strip()
        if eq_m:
            val = float(eq_m.group(1))
            spot["hero_equity"] = val / 100.0 if val > 1.0 else val
        if pot_m:
            spot["pot"] = float(pot_m.group(1))
        if call_m:
            spot["bet_to_call"] = float(call_m.group(1))
        if re.search(r"Players:|Names:", block, re.IGNORECASE):
            redacted += 1
        rec, rec_red = _parse_hrc_simple_spot(spot, idx)
        records.append(rec)
        redacted += rec_red

    if not records:
        raise ValueError(_UNSUPPORTED_MSG)

    return ParsedBatchResult(
        source_format=SourceFormat.HRC,
        total_hands_read=len(blocks),
        sanitized_hands=tuple(records),
        truncated_by_limit=len(blocks) > max_hands,
        pii_tokens_redacted=redacted,
        sanitized_fingerprint=_fingerprint_records(records),
    )


def _fingerprint_records(records: list[SanitizedHandRecord]) -> str:
    canonical = [
        (
            r.hand_index,
            r.source_format.value,
            r.regime_seal.value,
            r.structure_id,
            round(r.buyin_usd, 4),
            r.is_pko,
            round(r.small_blind, 4),
            round(r.big_blind, 4),
            round(r.ante, 4),
            r.button_idx,
            tuple(round(s, 4) for s in r.stacks),
            tuple(round(p, 4) for p in r.payouts),
            tuple(round(b, 4) for b in r.bounties),
            r.hero_idx,
            r.primary_villain_idx,
            r.hero_action,
            r.active_players_in_pot,
            round(r.pot_chips, 4),
            round(r.bet_to_call_chips, 4),
        )
        for r in records
    ]
    raw = json.dumps(canonical, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _validate_raw_text(raw_text: str) -> str:
    stripped_bom = raw_text.lstrip("\ufeff")
    if not stripped_bom or not stripped_bom.strip():
        raise ValueError(_UNSUPPORTED_MSG)
    if len(raw_text.encode("utf-8")) > MAX_PAYLOAD_BYTES:
        raise ValueError(_PAYLOAD_LIMIT_MSG)
    return stripped_bom.replace("\r\n", "\n")


def parse_hh_batch(raw_text: str, *, max_hands: int = MAX_HANDS_PER_BATCH) -> ParsedBatchResult:
    """Faz parse e sanitizacao Zero-PII de um lote PS, GG ou HRC."""
    normalized = _validate_raw_text(raw_text)
    effective_limit = max(1, min(MAX_HANDS_PER_BATCH, max_hands))
    stripped = normalized.lstrip()

    if stripped.startswith(("{", "[")):
        return _parse_hrc_json_batch(stripped, effective_limit)

    summary = _extract_tournament_summary(normalized)
    raw_chunks = [c for c in _HAND_SPLIT_RE.split(normalized) if c.strip()]
    hand_blocks = [c for c in raw_chunks if _ANY_HAND_START_RE.match(c)]

    if not hand_blocks:
        if re.search(r"Stacks:\s*\[?[0-9.,\s]+\]?", normalized, re.IGNORECASE):
            return _parse_hrc_text_batch(normalized, effective_limit)
        raise ValueError(_UNSUPPORTED_MSG)

    records: list[SanitizedHandRecord] = []
    out_of_scope_counts: Counter[str] = Counter()
    total_redacted = 0
    detected_format = SourceFormat.UNKNOWN
    for block in hand_blocks[:effective_limit]:
        rec, _sanitized_block, redacted, violation = _parse_single_text_hand(block, len(records) + 1, summary)
        if violation is not None or rec is None:
            out_of_scope_counts[violation or "unsupported_non_nlhe_mtt"] += 1
            continue
        if detected_format == SourceFormat.UNKNOWN:
            detected_format = rec.source_format
        records.append(rec)
        total_redacted += redacted

    if not records:
        if sum(out_of_scope_counts.values()) > 0:
            raise ValueError(_build_scope_error_msg(out_of_scope_counts))
        raise ValueError(_UNSUPPORTED_MSG)

    return ParsedBatchResult(
        source_format=detected_format,
        total_hands_read=len(hand_blocks),
        sanitized_hands=tuple(records),
        truncated_by_limit=len(hand_blocks) > effective_limit,
        pii_tokens_redacted=total_redacted,
        sanitized_fingerprint=_fingerprint_records(records),
        out_of_scope_excluded=sum(out_of_scope_counts.values()),
        out_of_scope_reasons=tuple(sorted(out_of_scope_counts.items())),
    )


def sanitize_hh_text(raw_text: str) -> tuple[str, int]:
    """Devolve texto sanitizado (apenas Hero/Villain_k) e contagem de tokens redigidos."""
    normalized = _validate_raw_text(raw_text)
    stripped = normalized.lstrip()
    if stripped.startswith(("{", "[")):
        batch = _parse_hrc_json_batch(stripped, MAX_HANDS_PER_BATCH)
        safe_payload = {
            "source_format": batch.source_format.value,
            "total_hands_read": batch.total_hands_read,
            "spots": [
                {
                    "hand_index": h.hand_index,
                    "regime_seal": h.regime_seal.value,
                    "seat_labels": list(h.seat_labels),
                    "stacks": list(h.stacks),
                    "payouts": list(h.payouts),
                    "bounties": list(h.bounties),
                    "hero_position": h.hero_position,
                    "hero_action": h.hero_action,
                }
                for h in batch.sanitized_hands
            ],
        }
        return json.dumps(safe_payload, ensure_ascii=True), batch.pii_tokens_redacted

    summary = _extract_tournament_summary(normalized)
    raw_chunks = [c for c in _HAND_SPLIT_RE.split(normalized) if c.strip()]
    hand_blocks = [c for c in raw_chunks if _ANY_HAND_START_RE.match(c)]
    if not hand_blocks:
        batch = _parse_hrc_text_batch(normalized, MAX_HANDS_PER_BATCH)
        return json.dumps({"source_format": "hrc", "spots": len(batch.sanitized_hands)}), batch.pii_tokens_redacted

    sanitized_blocks: list[str] = []
    out_of_scope_counts: Counter[str] = Counter()
    total_redacted = 0
    for block in hand_blocks[:MAX_HANDS_PER_BATCH]:
        rec, s_block, redacted, violation = _parse_single_text_hand(block, len(sanitized_blocks) + 1, summary)
        if violation is not None or rec is None:
            out_of_scope_counts[violation or "unsupported_non_nlhe_mtt"] += 1
            continue
        sanitized_blocks.append(s_block)
        total_redacted += redacted
    if not sanitized_blocks and sum(out_of_scope_counts.values()) > 0:
        raise ValueError(_build_scope_error_msg(out_of_scope_counts))
    return "\n\n".join(sanitized_blocks), total_redacted
