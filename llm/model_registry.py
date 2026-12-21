"""Registro unificado de modelos de fronteira  SOTA v8.0 GOLD.

Fonte: estudo de fronteira de 2026-08-21, **verificado campo a campo** contra
documentacao autoritativa antes de virar codigo. As divergencias encontradas
estao anotadas em CORRECOES_APLICADAS e nos comentarios de cada entrada.

O estudo original, se aplicado literalmente, produziria HTTP 400 em toda
chamada Anthropic (usava `budget_tokens`, removido da API) e subestimaria o
preco do GPT-5.6 Luna em 5x.

Verificado em 2026-08-21 contra:
  - Anthropic: documentacao oficial da Messages API (skill claude-api)
  - OpenAI...: developers.openai.com/api/docs/models
  - Google...: ai.google.dev/gemini-api/docs/{models,thinking}
"""

from __future__ import annotations

from datetime import date
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field, model_validator

# ==============================================================================
# CORRECOES APLICADAS AO ESTUDO DE FRONTEIRA
# ==============================================================================
# Mantidas em codigo, e nao so no relatorio, porque cada uma corresponde a um
# modo de falha real que voltaria se alguem "restaurasse" o registro original.

CORRECOES_APLICADAS: dict[str, str] = {
    "anthropic.budget_tokens": (
        "CRITICO. O estudo usa thinking={'type':'enabled','budget_tokens':N}. "
        "Esse parametro foi REMOVIDO e retorna HTTP 400 em Fable 5, Opus 5, "
        "Sonnet 5, Opus 4.8 e 4.7. O substituto e thinking={'type':'adaptive'} "
        "combinado com output_config.effort."
    ),
    "anthropic.mid_conversation_tool_changes": (
        "O beta header 'mid-conversation-tool-changes-2026-07-01' NAO consta na "
        "documentacao. O recurso real de instrucao mid-conversation sem "
        "invalidar cache e a mid-conversation SYSTEM MESSAGE: um bloco "
        "{'role':'system'} anexado a messages[], SEM beta header, disponivel em "
        "Opus 5 / Opus 4.8 / Fable 5 / Mythos 5 e NAO em Sonnet 5."
    ),
    "anthropic.server_side_fallback": (
        "CONFIRMADO CORRETO no estudo. 'server-side-fallback-2026-07-01' existe "
        "e deve acompanhar fallbacks='default' em Opus 5 e Fable 5, para tratar "
        "stop_reason='refusal'."
    ),
    "anthropic.sonnet5_max_output": (
        "O estudo diz 64k de saida para Sonnet 5. O correto e 128k, igual a "
        "Opus 5 e Fable 5. Saidas grandes exigem streaming."
    ),
    "anthropic.cache_minimo": (
        "O estudo afirma cache minimo de 512 tokens. O documentado e ~1024; "
        "prefixos menores simplesmente nao sao cacheados, em silencio."
    ),
    "anthropic.sampling": (
        "temperature / top_p / top_k foram REMOVIDOS e retornam 400 nos modelos "
        "da geracao 5. O estudo so menciona isso para a OpenAI."
    ),
    "openai.max_output": (
        "O estudo declara 64k (Sol/Terra) e 32k (Luna). A documentacao indica 128k para as tres variantes."
    ),
    "openai.contexto_luna": (
        "O estudo declara 512k de contexto para a Luna. A documentacao indica 1.05M para as tres variantes."
    ),
    "openai.preco_luna": (
        "CRITICO PARA ORCAMENTO. O estudo declara $1.00/$6.00 por 1M. A "
        "documentacao indica $0.20/$1.20  cinco vezes mais barato. Roteamento "
        "calibrado pelo numero do estudo escalonaria para modelos caros sem "
        "necessidade."
    ),
    "openai.effort_ultra": (
        "O estudo usa max_reasoning_effort='ultra'. A escala documentada vai de "
        "'none' a 'max'; 'ultra' nao aparece. Adotado 'max' e marcado como "
        "requer confirmacao no ambiente antes de uso em producao."
    ),
    "openai.sol_ultrafast": (
        "A variante 'gpt-5.6-sol-ultrafast' (Cerebras, 750 tps) NAO consta na "
        "lista de modelos da documentacao. Mantida fora do registro ativo  "
        "nao se declara como fato o que nao se conseguiu verificar."
    ),
    "google.thinking_level": (
        "CONFIRMADO. thinking_level existe e vai dentro de generation_config. "
        "gemini-3.7-flash aceita low/medium/high (sem 'minimal')."
    ),
    "google.thought_signatures": (
        "O estudo propoe include_thoughts=True e re-injecao manual da assinatura. "
        "O modelo documentado e outro: em modo STATEFUL o servidor gerencia as "
        "assinaturas sozinho; em modo STATELESS voce reenvia os blocos 'thought' "
        "exatamente como recebidos. Nao ha campo include_thoughts documentado."
    ),
    "google.gemini_36_flash_saida_e_preco": (
        "CORRIGIDO em 2026-09-08. O registro listava $0.50/$2.50 e saida de 64k. "
        "A especificacao base oficial documenta limite maximo de saida de 8.192 tokens "
        "e tabela regular de $0.75/$3.75 por 1M de tokens."
    ),
    "google.gemini_37_flash_status": (
        "PROMOVIDO a VERIFICADO em 2026-09-08. Preco ($0.75/$3.75) e saida (64k) "
        "confirmados pelo Model Card oficial de lancamento (Agosto/2026)."
    ),
    "google.breaking_changes_gemini_3x": (
        "CONFIRMADO em 2026-09-08. Parametros de amostragem tradicional (temperature, "
        "top_p, top_k) foram descontinuados/ignorados e penalidades (frequency_penalty, "
        "presence_penalty) produzem HTTP 400. Requisicoes com trailing role: 'model' "
        "sao rejeitadas com erro."
    ),
    "google.gemini_4_verified_2026_11": (
        "VERIFICADO em 2026-11-25 contra docs oficiais da Gemini API: "
        "(1) Implicit Cache exige prefixo minimo de 4096 tokens em Gemini 4 e 3.8/3.6 "
        "(2048 apenas em Gemini 2.5; delta incremental multi-turn de 2050 tokens); "
        "(2) thinking_level='xhigh' e exclusivo de gemini-4-neon, gemini-4-hydrogen e gemini-4-helium; "
        "(3) thinking_level='minimal' e valido em gemini-3.5-flash-lite e gemini-4-helium "
        "(rejeitado em Neon, Carbon, Argon, Hydrogen e 3.8 Flash); "
        "(4) Precos Standard oficiais: Neon $3.00/$15.00, Hydrogen $1.50/$7.50, "
        "Carbon/Argon $2.00/$10.00 ate 2026-11-30 e $4.00/$20.00 a partir de 2026-12-01."
    ),
}


class AdapterType(StrEnum):
    ANTHROPIC = "AnthropicAdapter"
    OPENAI = "OpenAIAdapter"
    GOOGLE = "GoogleGenAIAdapter"


class VerificationStatus(StrEnum):
    """Procedencia do dado. Nunca tratar INFERIDO como se fosse VERIFICADO."""

    VERIFICADO = "verificado"  # confirmado em doc autoritativa
    NAO_VERIFICADO = "nao_verificado"  # plausivel, sem confirmacao
    CORRIGIDO = "corrigido"  # o estudo errava; valor aqui e o corrigido


class ModelCapability(BaseModel):
    """Capacidade de um modelo, com procedencia explicita de cada bloco."""

    adapter: AdapterType
    model_name: str
    context_window_in: int
    max_output_tokens: int
    price_per_1m_in: float
    price_per_1m_out: float
    verification: VerificationStatus = VerificationStatus.VERIFICADO
    notas: str = ""

    #  Autorizacao -- ortogonal a capacidade
    # Um modelo pode ser plenamente capaz, ter preco verificado, e ainda assim
    # nao ser usado aqui. `verification` responde "este dado e confiavel?";
    # `autorizado` responde "esta malha usa este modelo?". Confundir os dois
    # levaria a marcar como nao verificado o que foi verificado e recusado.
    #
    # ESTADO EM 2026-09-07: nenhum modelo usa `autorizado=False`. Os dois que o
    # usariam -- a familia Fable -- foram RETIRADOS do registro no mesmo dia, e
    # por isso vivem em MODELOS_RETIRADOS. O campo fica como barreira para o
    # caso distinto que ele cobre: modelo que se quer NO catalogo (comparacao
    # de custo, referencia) e fora de ROTA. A lista estar vazia e declarado de
    # proposito -- nao confundir mecanismo presente com protecao exercitada.
    autorizado: bool = True
    motivo_nao_autorizado: str = ""

    # FAIXA DE ACESSO -- o discriminante que preco por token nao captura.
    # True  = alcancavel por cota de assinatura (Faixa.FLAT_FEE / Free Tier), com custo
    #         marginal zero DENTRO da cota; o excedente cai no preco de tabela.
    # False = existe apenas em pay-as-you-go, e todo uso e API_PAGA.
    # Declarado aqui, e nao em `Rota.faixa`, porque e propriedade do MODELO:
    # a rota escolhe a faixa que vai consumir, mas nao inventa acesso que a
    # assinatura nao da. O enum `Faixa` vive em routing_policy, que importa
    # este modulo -- por isso o campo e booleano e nao o enum: declarar o tipo
    # aqui inverteria a direcao da dependencia.
    #
    # ATENCAO AO DEFAULT: `False` aqui significa "nao declarado", e NAO
    # "confirmado sem cota" -- ausencia nunca e evidencia. Por isso a faixa e
    # declarada ENTRADA POR ENTRADA, e nao pelo default: modelo novo nasce sem
    # faixa levantada, que e o estado seguro, e o guard
    # `test_toda_faixa_e_declarada_e_nenhuma_vem_do_default` cobra a declaracao.
    #
    # LEVANTADO em 2026-09-07 pela delegacao ao Gemini 3.5 Flash-Lite (conduzida
    # pelo Gemini 3.6 Flash Low; registro
    # `REGISTRO-2026-09-07-delegacao-gemini-flash-lite-cinco-itens.md`): os 14
    # modelos ativos tem cota -- Anthropic por Claude Pro/Max, OpenAI por
    # Plus/Pro/Business, Google por Gemini Advanced e pelo free tier do AI
    # Studio. A familia Fable e a excecao, e foi por isso que saiu; o motivo
    # sobrevive em MODELOS_RETIRADOS.
    #
    # A ENTREGA ORIGINAL DA DELEGACAO INVERTIA ESTE DEFAULT para True. O dado
    # estava certo e o Tier 0 o confirmou; a implementacao, nao: um booleano
    # obrigatoriamente True para todos deixa de discriminar, e era justamente
    # este campo que separava o Astra do Fable. Corrigido em 2026-09-07.
    cota_por_assinatura: bool = False

    #  Anthropic
    # thinking adaptativo e o unico modo suportado na geracao 5.
    # budget_tokens NAO existe aqui de proposito: incluir o campo convidaria
    # alguem a preenche-lo, e o resultado seria 400.
    thinking_adaptive: bool = False
    effort: Literal["low", "medium", "high", "xhigh", "max"] | None = None
    beta_headers: list[str] = Field(default_factory=list)
    server_side_fallback: bool = False
    supports_mid_conversation_system: bool = False
    requires_streaming_above: int | None = None

    #  OpenAI
    # 'xhigh' entrou com o GPT-6 Astra (2026-09-03), entre 'high' e 'max'. A
    # escala anterior nao o tinha; 'ultra' continua fora porque nunca existiu
    # -- era invencao do estudo de fronteira. Ver CORRECOES_APLICADAS.
    reasoning_effort: Literal["none", "low", "medium", "high", "xhigh", "max"] | None = None
    supports_subagents: bool = False

    # Teto de esforco AUTORIZADO nesta malha, que e coisa diferente do que a
    # API aceita. Vazio = sem restricao propria; o limite e o da API.
    esforcos_autorizados: tuple[str, ...] = ()

    #  Google
    thinking_level: Literal["minimal", "low", "medium", "high", "xhigh"] | None = None
    thought_signature_mode: Literal["stateful", "stateless"] | None = None
    implicit_cache_min_tokens: int | None = None
    supports_flex_inference: bool = False
    scheduled_price_cliff_date: str | None = None
    scheduled_price_per_1m_in: float | None = None
    scheduled_price_per_1m_out: float | None = None

    #  Comum
    # Em TODOS os tres provedores os modelos de raciocinio rejeitam amostragem
    # legada. Deixar True e o padrao seguro.
    reject_legacy_sampling: bool = True

    @model_validator(mode="after")
    def _coerencia(self) -> ModelCapability:
        if self.adapter is AdapterType.ANTHROPIC and self.effort is None:
            raise ValueError(
                f"{self.model_name}: Anthropic exige 'effort'; sem ele nao ha "
                "como controlar profundidade, pois budget_tokens foi removido."
            )
        if self.adapter is AdapterType.GOOGLE and self.thinking_level is None:
            raise ValueError(f"{self.model_name}: Google exige 'thinking_level'.")
        if (
            self.adapter is AdapterType.GOOGLE
            and self.thinking_level == "xhigh"
            and self.model_name not in ("gemini-4-neon", "gemini-4-hydrogen", "gemini-4-helium")
        ):
            raise ValueError(
                f"{self.model_name}: thinking_level 'xhigh' e exclusivo de gemini-4-neon, gemini-4-hydrogen e gemini-4-helium."
            )
        if self.max_output_tokens > self.context_window_in:
            raise ValueError(f"{self.model_name}: saida maior que o contexto.")
        if self.esforcos_autorizados and self.reasoning_effort not in self.esforcos_autorizados:
            raise ValueError(
                f"{self.model_name}: esforco padrao '{self.reasoning_effort}' esta "
                f"fora do teto autorizado {self.esforcos_autorizados}."
            )
        if not self.autorizado and not self.motivo_nao_autorizado:
            raise ValueError(
                f"{self.model_name}: modelo nao autorizado exige motivo. Recusa "
                "sem motivo registrado vira folclore em duas semanas."
            )
        return self


# ==============================================================================
# REGISTRO
# ==============================================================================

GPT_6_0_SOL = "gpt-6.0-sol"
GPT_5_6_SOL = "gpt-5.6-sol"


_MOTIVO_DESCONTINUADO_GEMINI_31_PRO = (
    "Descontinuado em 2026-11-21 (Gemini 3.1 Pro aposentado). Substituido pela familia Gemini 4 (Neon/Argon/Hydrogen)."
)

MODEL_REGISTRY: dict[str, ModelCapability] = {
    # - ANTHROPIC - Geracao 5.5 (Atualizada 2026-10-20)
    "claude-opus-5.5": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-opus-5-5",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=131_072,
        price_per_1m_in=4.00,
        price_per_1m_out=20.00,
        thinking_adaptive=True,
        effort="xhigh",
        server_side_fallback=True,
        beta_headers=["server-side-fallback-2026-07-01"],
        supports_mid_conversation_system=True,
        requires_streaming_above=16_000,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Claude Opus 5.5: Primario canonico de Governanca e Codigo Cirurgico (Tier 1 / CHICO). "
            "Opera via Claude Code e integrado no Antigravity App Desktop 2.35.1 (Solo e Orchestrator)."
        ),
    ),
    "claude-sonnet-5.5": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-sonnet-5-5",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=131_072,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        thinking_adaptive=True,
        effort="high",
        supports_mid_conversation_system=False,
        requires_streaming_above=16_000,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Claude Sonnet 5.5: executor de Engenharia de Software e Construcao Multi-arquivo. "
            "Opera via Claude Code e integrado no Antigravity App Desktop 2.35.1 como executor, "
            "sem funcao solo ou de orquestrador."
        ),
    ),
    "claude-haiku-5.5": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-haiku-5-5",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=65_536,
        price_per_1m_in=0.10,
        price_per_1m_out=0.50,
        thinking_adaptive=False,
        effort="low",
        supports_mid_conversation_system=False,
        requires_streaming_above=16_000,
        verification=VerificationStatus.VERIFICADO,
        notas="Claude Haiku 5.5: Modelo Tier 1 de Fast Operations da Anthropic (trio com Gemini 3.5 Flash-Lite e GPT-6 Luna).",
    ),
    # - ANTHROPIC - Geracao 5 (mantida disponivel; Haiku 4.5 tem regra propria)
    # FAIXA DE ASSINATURA SUSPENSA (Tier 0, 2026-11-12): a assinatura flat-fee
    # Anthropic Pro/Max esta temporariamente desativada; cota_por_assinatura=False
    # em toda a familia ate reativacao expressa do Tier 0.
    "claude-opus-5": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-opus-5",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=131_072,
        price_per_1m_in=5.00,
        price_per_1m_out=25.00,
        thinking_adaptive=True,
        effort="xhigh",
        server_side_fallback=True,
        beta_headers=["server-side-fallback-2026-07-01"],
        supports_mid_conversation_system=True,
        requires_streaming_above=16_000,
        autorizado=True,
        notas="Thinking ligado por padrao. xhigh e o ponto recomendado p/ coding.",
    ),
    "claude-sonnet-5": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-sonnet-5",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=131_072,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        thinking_adaptive=True,
        effort="high",
        supports_mid_conversation_system=False,
        requires_streaming_above=16_000,
        verification=VerificationStatus.CORRIGIDO,
        autorizado=True,
        notas=("Saida corrigida p/ 128k. Preco $2/$10 corrente."),
    ),
    #  ANTHROPIC  Geracao 4.6  disponiveis, FORA do Tier 1
    # O Tier 0 (2026-09-07) confirmou que Opus 4.6 e Sonnet 4.6 estao
    # disponiveis e podem ser usados, mas que o Tier 1 se refere ao Opus 5 e ao
    # Sonnet 5. Ficam aqui como fallback e delegacao economica -- catalogados,
    # nao promovidos. Nenhuma ROTA os usa hoje; entrar em rota e decisao de
    # politica do Tier 0.
    "claude-opus-4-6": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-opus-4-6",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=131_072,
        price_per_1m_in=5.00,
        price_per_1m_out=25.00,
        thinking_adaptive=True,
        effort="high",  # a escala da 4.6 NAO tem 'xhigh'; ele chegou na 4.7
        supports_mid_conversation_system=False,
        requires_streaming_above=16_000,
        # DIFERENCA REAL DE GERACAO, e nao descuido: a 4.6 ACEITA amostragem
        # legada, enquanto a geracao 5 devolve 400. Marcar True aqui faria o
        # adaptador recusar parametro valido.
        reject_legacy_sampling=False,
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado=(
            "Descontinuado das rotas vigentes pelo Tier 0 em 2026-11-10: "
            "politica de descontinuacao por geracao -- todo Claude abaixo da "
            "geracao 5 esta retirado. Mantido no catalogo como referencia."
        ),
        notas=(
            "Verificado em 2026-09-07 (skill claude-api + claude.com/pricing). "
            "Disponivel, porem FORA do Tier 1 por decisao do Tier 0: o nucleo "
            "e Opus 5 e Sonnet 5. Utilidade prevista: fallback e delegacao "
            "economica. `budget_tokens` aqui esta DEPRECIADO mas ainda "
            "funcional -- escape transitorio, nao padrao para codigo novo."
        ),
    ),
    "claude-sonnet-4-6": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-sonnet-4-6",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=131_072,
        price_per_1m_in=3.00,
        price_per_1m_out=15.00,
        thinking_adaptive=True,
        effort="high",
        supports_mid_conversation_system=False,
        requires_streaming_above=16_000,
        reject_legacy_sampling=False,
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado=(
            "Descontinuado das rotas vigentes pelo Tier 0 em 2026-11-10: "
            "politica de descontinuacao por geracao -- todo Claude abaixo da "
            "geracao 5 esta retirado. Mantido no catalogo como referencia."
        ),
        notas=(
            "Verificado em 2026-09-07. $3/$15 -- ESTE e o modelo que custa "
            "$3/$15, e nao o Sonnet 5, que custa $2/$10. Foi exatamente essa "
            "troca que o registro carregava ate hoje. "
            "Disponivel e fora do Tier 1; candidato a operacoes rapidas e "
            "delegacao economica. Note que o Sonnet 5 e MAIS BARATO que ele: "
            "so preferir a 4.6 com razao declarada que nao seja preco."
        ),
    ),
    "claude-haiku-4-5": ModelCapability(
        adapter=AdapterType.ANTHROPIC,
        model_name="claude-haiku-4-5",
        cota_por_assinatura=False,
        context_window_in=1_000_000,
        max_output_tokens=65_536,
        price_per_1m_in=0.80,
        price_per_1m_out=4.00,
        thinking_adaptive=False,
        effort="low",
        supports_mid_conversation_system=False,
        requires_streaming_above=16_000,
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado=(
            "Retirado das rotas vigentes do projeto por decisao do Tier 0 em 2026-10-20; "
            "substituido por claude-haiku-5-5. Mantido como referencia historica."
        ),
        notas="Retirado das rotas vigentes do projeto em 2026-10-20.",
    ),
    #  OPENAI  GPT-5.6 (Descontinuado em 2026-10-20 pelo Tier 0)
    # FAIXA DE ASSINATURA SUSPENSA (Tier 0, 2026-11-12): a assinatura flat-fee
    # OpenAI Plus/Pro esta temporariamente desativada; cota_por_assinatura=False
    # em toda a familia ate reativacao expressa do Tier 0.
    GPT_5_6_SOL: ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name=GPT_5_6_SOL,
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=131_072,
        price_per_1m_in=4.00,
        price_per_1m_out=20.00,
        reasoning_effort="max",
        supports_subagents=True,
        verification=VerificationStatus.CORRIGIDO,
        autorizado=False,
        motivo_nao_autorizado="Descontinuado em 2026-10-20 em favor de gpt-6.0-sol.",
        notas="Descontinuado em 2026-10-20 em favor de gpt-6.0-sol.",
    ),
    "gpt-5.6-terra": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-5.6-terra",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=131_072,
        price_per_1m_in=2.00,
        price_per_1m_out=12.00,
        reasoning_effort="high",
        verification=VerificationStatus.CORRIGIDO,
        autorizado=False,
        motivo_nao_autorizado="Descontinuado em 2026-10-20 em favor de gpt-6.0-terra.",
    ),
    "gpt-5.6-luna": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-5.6-luna",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=131_072,
        price_per_1m_in=0.20,
        price_per_1m_out=1.20,
        reasoning_effort="low",
        verification=VerificationStatus.CORRIGIDO,
        autorizado=False,
        motivo_nao_autorizado="Descontinuado em 2026-10-20 em favor de gpt-6.0-luna.",
        notas=("Descontinuado em favor de gpt-6.0-luna."),
    ),
    # - GOOGLE - Frontier & Geracao 4 / 3.8 / 3.1
    "gemini-4-argon": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-4-argon",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        thinking_level="high",
        thought_signature_mode="stateful",
        implicit_cache_min_tokens=4096,
        supports_flex_inference=True,
        scheduled_price_cliff_date="2026-12-01",
        scheduled_price_per_1m_in=4.00,
        scheduled_price_per_1m_out=20.00,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Google Gemini 4 Argon (GA 2026-10-13). Integrante do apice Tier 1 / "
            "Coletivo CHICO; atua como Orchestrator no Antigravity App ao lado de Carbon, Neon "
            "e Claude Opus 5.5. "
            "Preco promocional $2.00/$10.00 ate 2026-11-30; cliff para $4.00/$20.00 "
            "em 2026-12-01 (Batch/Flex 50% off). Hop nao-streaming limitado a 32768 tokens."
        ),
    ),
    "gemini-pro-latest": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-pro-latest",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=2.00,
        price_per_1m_out=12.00,
        thinking_level="high",
        thought_signature_mode="stateful",
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado=_MOTIVO_DESCONTINUADO_GEMINI_31_PRO,
        notas=(
            "Gemini 3.1 Pro (entrypoint primario anterior: gemini-pro-latest; "
            "DESCONTINUADO em 2026-11-21). Nao deve mais ser usado como rota "
            "ativa nem fallback; substituido pela familia Gemini 4 (Neon/Argon/Hydrogen)."
        ),
    ),
    "gemini-3.1-pro-preview-customtools": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-3.1-pro-preview-customtools",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=2.00,
        price_per_1m_out=12.00,
        thinking_level="high",
        thought_signature_mode="stateful",
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado=_MOTIVO_DESCONTINUADO_GEMINI_31_PRO,
        notas=(
            "Gemini 3.1 Pro (1o failover anterior de gemini-pro-latest; "
            "DESCONTINUADO em 2026-11-21). Removido das rotas ativas e fallbacks; "
            "substituido pela familia Gemini 4 (Neon/Argon/Hydrogen)."
        ),
    ),
    "gemini-3.1-pro-preview": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-3.1-pro-preview",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=2.00,
        price_per_1m_out=12.00,
        thinking_level="high",
        thought_signature_mode="stateful",
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado=_MOTIVO_DESCONTINUADO_GEMINI_31_PRO,
        notas=(
            "Gemini 3.1 Pro (2o failover anterior de gemini-pro-latest; "
            "DESCONTINUADO em 2026-11-21). Removido das rotas ativas e fallbacks; "
            "benchmarks historicos de fevereiro/2026 preservados apenas para "
            "rastreabilidade documental."
        ),
    ),
    "gemini-4-carbon": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-4-carbon",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        thinking_level="high",
        thought_signature_mode="stateful",
        implicit_cache_min_tokens=4096,
        supports_flex_inference=True,
        scheduled_price_cliff_date="2026-12-01",
        scheduled_price_per_1m_in=4.00,
        scheduled_price_per_1m_out=20.00,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Google Gemini 4 Carbon (GA 2026-11-10): integrante do trio de apice Tier 1 "
            "(GraphWalks 96.2%, RiemannBench 80.0%). Opera SOLO e como Orquestrador no "
            "Antigravity App 2.35.1 ao lado de Argon, Neon e Claude Opus 5.5. Preco $2.00/$10.00 ate "
            "2026-11-30; cliff para $4.00/$20.00 em 2026-12-01 (Implicit Cache $0.10 -> $0.20; Flex/Batch 50% off)."
        ),
    ),
    "gemini-4-neon": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-4-neon",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=3.00,
        price_per_1m_out=15.00,
        thinking_level="high",
        thought_signature_mode="stateful",
        implicit_cache_min_tokens=4096,
        supports_flex_inference=True,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Google Gemini 4 Neon (GA 2026-11-18): titular Tier 1 / Coletivo CHICO "
            "para Planejamento e Orquestracao (junto de Argon, Carbon e Claude Opus 5.5) e provas PMev "
            "(RiemannBench 84.0% > Carbon 80.0%; GraphWalks 95.2%). Standard $3.00/$15.00 "
            "(Implicit Cache $0.15; Flex/Batch $1.50/$7.50); suporta thinking_level='xhigh'."
        ),
    ),
    "gemini-4-hydrogen": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-4-hydrogen",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=1.50,
        price_per_1m_out=7.50,
        thinking_level="high",
        thought_signature_mode="stateful",
        implicit_cache_min_tokens=4096,
        supports_flex_inference=True,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Google Gemini 4 Hydrogen (GA 2026-11-12): executor Tier 1 / "
            "Coletivo CHICO no Orchestrator; executa sob Argon, Carbon, Neon ou Claude Opus 5.5 "
            "e ao lado de Claude Sonnet 5.5 como executor. "
            "Disponivel no Free Tier e Paid Standard $1.50/$7.50 (Implicit Cache $0.075; "
            "Flex/Batch $0.75/$3.75); suporta thinking_level='xhigh' (AA Index 26.9 -> 51.0 -> 54.0)."
        ),
    ),
    "gemini-4-helium": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-4-helium",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=1.50,
        price_per_1m_out=7.50,
        thinking_level="high",
        thought_signature_mode="stateful",
        implicit_cache_min_tokens=4096,
        supports_flex_inference=True,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Google Gemini 4 Helium (lancamento 2026-12-18; verificado em 2026-12-20 contra "
            "OpenRouter / Artificial Analysis v5.1): FastOpps, evolucao do Gemini 4 Hydrogen — "
            "Executor preferencial Tier 1 / Coletivo CHICO no modo bifasico Orchestrator "
            "(sob Argon, Carbon, Neon ou Claude Opus 5.5) e execucao solo permitida. "
            "Precos identicos ao Hydrogen: Standard $1.50/$7.50, Batch/Flex $0.75/$3.75, "
            "Cache Read $0.075 Std / $0.0375 Batch; contexto 1M in / 65k out; "
            "thinking_level: minimal/low/medium/high/xhigh. "
            "AA Intelligence Index v5.1 (Xhigh): 55 (vs Hydrogen 54.0, Neon ~59 a 2x o custo); "
            ">40% menos tokens de saida e 20%-30% menor custo real de execucao em menos turnos "
            "(tarefas em ate 0.8 min no modo minimal)."
        ),
    ),
    "gemini-3.8-flash": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-3.8-flash",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=0.75,
        price_per_1m_out=3.75,
        thinking_level="high",
        thought_signature_mode="stateful",
        implicit_cache_min_tokens=4096,
        supports_flex_inference=True,
        scheduled_price_cliff_date="2027-01-01",
        scheduled_price_per_1m_in=1.50,
        scheduled_price_per_1m_out=7.50,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Modelo de fronteira da geracao Gemini 3.8 lancado em Setembro/2026. "
            "Motor primario do sistema (90.8% Terminal-Bench, 95.3% GPQA Diamond). "
            "CONFIRMADO VIGENTE pelo Tier 0 em 2026-11-10: a descontinuacao atinge "
            "gemini-3.7-flash e abaixo na familia flash (nao flash-lite); o 3.8 "
            "permanece Tier 1. Papel confirmado pelo Tier 0 em 2026-11-10: "
            "extraordinario orquestrador e agente -- permanece em funcoes "
            "elevadas da malha sob logica de ROI (geracao avancada nao e "
            "sinonimo de funcao mais alta; o encaixe e por desempenho "
            "medido, nao por novidade). "
            "Preco promocional ($0.75/$3.75) vigente ate 31/12/2026; a partir de "
            "01/01/2027 a tabela passa a $1.50/$7.50. Suporta thinking_level em "
            "low, medium e high, alem de thinking_budget. Variante "
            "gemini-3.8-flash-cyber restrita ao Fairwind Program."
        ),
    ),
    "gemini-3.7-flash": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-3.7-flash",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=0.75,
        price_per_1m_out=3.75,
        thinking_level="high",
        thought_signature_mode="stateful",
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado=(
            "Retirado das rotas vigentes por decisao do Tier 0 em 2026-10-20; "
            "substituido por gemini-3.8-flash. Mantido no catalogo como referencia historica."
        ),
        notas=("Retirado das rotas vigentes em 2026-10-20; entrada historica nao autorizada."),
    ),
    "gemini-3.6-flash": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-3.6-flash",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=8_192,
        price_per_1m_in=0.75,
        price_per_1m_out=3.75,
        thinking_level="high",
        thought_signature_mode="stateful",
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado="Descontinuado formalmente pelo Google em Outubro/2026. Causa de loops HTTP 503.",
        notas=("Descontinuado em Outubro/2026."),
    ),
    "gemini-3.5-flash": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-3.5-flash",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=0.35,
        price_per_1m_out=1.50,
        thinking_level="high",
        thought_signature_mode="stateful",
        verification=VerificationStatus.VERIFICADO,
        autorizado=False,
        motivo_nao_autorizado="Descontinuado formalmente pelo Google em Outubro/2026.",
        notas="Descontinuado em Outubro/2026.",
    ),
    "gemini-3.5-flash-lite": ModelCapability(
        adapter=AdapterType.GOOGLE,
        model_name="gemini-3.5-flash-lite",
        cota_por_assinatura=True,
        context_window_in=1_048_576,
        max_output_tokens=65_536,
        price_per_1m_in=0.30,
        price_per_1m_out=2.50,
        thinking_level="low",
        thought_signature_mode="stateless",
        supports_flex_inference=True,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Camada 1: Triagem, parsing rapido e borda de baixa latencia (>200 tok/s). "
            "Suporta thinking_level em 'minimal' (para extracao JSON ultrarrapida), "
            "'medium' e 'high' (para subagentes de codigo/shell). "
            "CONFIRMADO VIGENTE pelo Tier 0 em 2026-11-10: e o modelo fast operations "
            "primario da malha; NAO e gratuito -- e o modelo PAGO mais barato da "
            "familia (standard $0.30/$2.50 por 1M; flex/batch $0.15/$1.25), "
            "customizado para tarefas de altissimo volume, baixa latencia, "
            "triagem, linting e rotinas frequentes. Benchmarks publicos "
            "(card do fabricante, jul/2026): SWE-Bench Pro 54.2% -- acima do "
            "Gemini 3 Flash e perto do GPT-5.4 mini --, Terminal-Bench 2.1 "
            "54.0%, OSWorld-Verified 74.0%, MLE-Bench 39.2%, GPQA Diamond "
            "83.8%, ~350 tok/s de saida. A descontinuacao atinge o "
            "gemini-3.5-flash (nao-lite) e os 3.6/3.7-flash, NAO este nem "
            "o 3.8-flash."
        ),
    ),
    # - OPENAI - Geracao 6.0 (Atualizada 2026-10-20)
    "gpt-6.0-sol": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-6-sol",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=128_000,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        reasoning_effort="max",
        supports_subagents=True,
        verification=VerificationStatus.VERIFICADO,
        notas="OpenAI ChatGPT 6.0 Sol: Primario de raciocinio analitico profundo e deducao formal.",
    ),
    "chatgpt-6.0-sol": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-6-sol",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=128_000,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        reasoning_effort="max",
        supports_subagents=True,
        verification=VerificationStatus.VERIFICADO,
        notas="Alias de gpt-6.0-sol.",
    ),
    "gpt-6.0-terra": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-6.1-sol",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=128_000,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        reasoning_effort="high",
        supports_subagents=True,
        verification=VerificationStatus.VERIFICADO,
        notas="Alias interno Terra roteado para o modelo API suportado gpt-6.1-sol.",
    ),
    "chatgpt-6.0-terra": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-6.1-sol",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=128_000,
        price_per_1m_in=2.00,
        price_per_1m_out=10.00,
        reasoning_effort="high",
        supports_subagents=True,
        verification=VerificationStatus.VERIFICADO,
        notas="Alias de chatgpt-6.0-terra.",
    ),
    "gpt-6.0-luna": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-6-luna",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=128_000,
        price_per_1m_in=0.10,
        price_per_1m_out=0.50,
        reasoning_effort="low",
        supports_subagents=True,
        verification=VerificationStatus.VERIFICADO,
        notas="OpenAI ChatGPT 6.0 Luna: Fast operations opcional da familia ChatGPT 6.0.",
    ),
    "chatgpt-6.0-luna": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-6-luna",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=128_000,
        price_per_1m_in=0.10,
        price_per_1m_out=0.50,
        reasoning_effort="low",
        supports_subagents=True,
        verification=VerificationStatus.VERIFICADO,
        notas="Alias de chatgpt-6.0-luna.",
    ),
    # - OPENAI - Geracao 5.6 (Descontinuada em 2026-10-20 pelo Tier 0)
    "chatgpt-5.6-sol": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name=GPT_5_6_SOL,
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        max_output_tokens=131_072,
        price_per_1m_in=4.00,
        price_per_1m_out=20.00,
        reasoning_effort="max",
        supports_subagents=True,
        verification=VerificationStatus.CORRIGIDO,
        autorizado=False,
        motivo_nao_autorizado="Descontinuado em 2026-10-20 em favor do ChatGPT 6.0 Sol.",
        notas="Descontinuado em favor do ChatGPT 6.0 Sol.",
    ),
    #  OPENAI  GPT-6 (2026-09-03)
    # FAIXA DE ASSINATURA SUSPENSA (Tier 0, 2026-11-12): assinatura flat-fee
    # OpenAI temporariamente desativada; cota_por_assinatura=False ate reativacao.
    "gpt-6-astra": ModelCapability(
        adapter=AdapterType.OPENAI,
        model_name="gpt-6-astra",
        cota_por_assinatura=False,
        context_window_in=1_050_000,
        # A pagina do Astra escreve "128,000 max output tokens". A familia 5.6
        # usa 131_072 ("128K"). Sao numeros diferentes e o menor e o seguro:
        # estourar o teto devolve 400. NAO "harmonizar" com os irmaos.
        max_output_tokens=128_000,
        price_per_1m_in=10.00,
        price_per_1m_out=50.00,
        reasoning_effort="low",
        esforcos_autorizados=("low", "medium"),
        supports_subagents=True,
        verification=VerificationStatus.VERIFICADO,
        notas=(
            "Verificado em 2026-09-07 contra developers.openai.com/api/docs/"
            "models/gpt-6-astra: 1.05M de janela (922k de entrada maxima), "
            "128k de saida, corte de conhecimento 2026-04-30, cache de entrada "
            "a $1. A API aceita ate 'max'; o Tier 0 autorizou SO 'low' e "
            "'medium'. "
            "GPT-6 Astra e Gemini 4 Argon compartilham da mesma situacao no Tier 1 / CHICO: "
            "sao os modelos mais potentes e poderosos do ecossistema e, por serem mais custosos, "
            "devem ser usados estritamente de forma pontual (escalonamento). "
            "FAIXA DE ACESSO -- o que de fato o separa do Fable: o Astra tem "
            "as DUAS (cota de assinatura e pay-as-you-go), e o Fable so a "
            "segunda. ATENCAO (Tier 0, 2026-11-12): a assinatura flat-fee "
            "OpenAI esta temporariamente desativada -- a cota de assinatura "
            "esta SUSPENSA e cota_por_assinatura=False ate reativacao; "
            "permanece o pay-as-you-go. Por token os dois empatam em $10/$50; "
            "dentro da cota o "
            "custo marginal do Astra e ZERO, e e por isso que 'mais barato que "
            "o Fable' e verdade apesar do empate de tabela. "
            "A cota e por TETO DE MENSAGENS (semanal/mensal nos planos Pro), "
            "nao por token -- entao o teto low/medium PRESERVA A COTA: esforco "
            "alto consome o mesmo numero de mensagens gastando muito mais "
            "raciocinio, e o excedente cai no preco cheio. "
            "Fast mode DOBRA a tabela ($20/$100). Nao ativar sem decisao "
            "explicita de custo do Tier 0."
        ),
    ),
}

# Escala de esforco da OpenAI. 'xhigh' entrou com o GPT-6 Astra; 'ultra' NUNCA
# existiu -- era invencao do estudo de fronteira, e a ausencia dele aqui e o
# que impede a invencao de voltar por uma porta lateral.
ESFORCOS_OPENAI_VALIDOS: frozenset[str] = frozenset({"none", "low", "medium", "high", "xhigh", "max"})


def modelos_nao_autorizados() -> dict[str, str]:
    """Alias -> motivo, para os modelos conhecidos que esta malha nao usa.

    Derivado do registro, e nao mantido a mao: uma segunda lista divergiria do
    campo `autorizado` no primeiro descuido -- que e o defeito que a secao 7 do
    CLAUDE.md documenta.
    """
    return {alias: cap.motivo_nao_autorizado for alias, cap in MODEL_REGISTRY.items() if not cap.autorizado}


# RETIRADOS por decisao do Tier 0 -- conhecidos, verificados e fora de uso.
# Terceira categoria, distinta das outras duas: NAO_VERIFICADOS sao dados que
# nao se conseguiu confirmar; estes foram confirmados e recusados. Apagar sem
# deixar rastro faria o proximo a olhar o registro concluir que a Anthropic nao
# tem modelo de topo -- e reintroduzi-los em duas semanas.
MODELOS_RETIRADOS: dict[str, str] = {
    "claude-fable-5": (
        "Tier 0, 2026-09-07: RETIRADO da integracao. So existe em "
        "pay-as-you-go -- confirmado em claude.com/pricing: nao entra em plano "
        "de assinatura, Pro e Max o alcancam apenas por 'usage credits'. "
        "Terceiro melhor modelo disponivel; a recusa e de FAIXA DE ACESSO, nao "
        "de capacidade nem de preco unitario ($10/$50, empatado com o Astra)."
    ),
    "claude-fable-5-1": (
        "Tier 0, 2026-09-07: RETIRADO da integracao, pelo mesmo motivo do "
        "Fable 5. SEGUNDO melhor modelo disponivel, atras so do GPT-6 Astra, "
        "e ainda assim fora: sem cota de assinatura, cada chamada e compra de "
        "token. O Astra tem as duas faixas -- e essa assimetria, e nao o preco "
        "de tabela, e o que separa os dois."
    ),
    "swe-1.6-slow": (
        "Tier 0, 2026-11-25: RETIRADO por evolucao do Devin Next. "
        "Substituido por Devin Next SWE 1.7 Slow (swe-1.7-slow) ao lado de SWE 2.0 Flash Medium."
    ),
}


# Deliberadamente FORA do registro: gpt-5.6-sol-ultrafast.
# Nao consta na documentacao de modelos da OpenAI. Ver CORRECOES_APLICADAS.
MODELOS_NAO_VERIFICADOS: dict[str, str] = {
    "gpt-5.6-sol-ultrafast": (
        "Citado no estudo (Cerebras, 750 tps, $7.50/$40) mas ausente da "
        "documentacao. Adicionar ao registro apenas apos confirmar via "
        "GET /v1/models no ambiente."
    ),
}


def get(alias: str) -> ModelCapability:
    """Devolve a capacidade do modelo, ou erro claro se o alias for invalido."""
    if alias not in MODEL_REGISTRY:
        extra = ""
        if alias in MODELOS_RETIRADOS:
            extra = f" RETIRADO: {MODELOS_RETIRADOS[alias]}"
        elif alias in MODELOS_NAO_VERIFICADOS:
            extra = f" MOTIVO: {MODELOS_NAO_VERIFICADOS[alias]}"
        raise KeyError(f"Modelo '{alias}' nao esta no registro. Disponiveis: {sorted(MODEL_REGISTRY)}.{extra}")
    return MODEL_REGISTRY[alias]


def custo_estimado(
    alias: str,
    tokens_in: int,
    tokens_out: int,
    *,
    as_of: date | None = None,
    flex_or_batch: bool = False,
    cached_tokens_in: int = 0,
) -> float:
    """Custo em USD, ciente de price cliffs, Flex/Batch (50% off) e Implicit Cache (95% off)."""
    c = get(alias)
    effective_date = as_of if as_of is not None else date.today()
    p_in = c.price_per_1m_in
    p_out = c.price_per_1m_out
    if (
        c.scheduled_price_cliff_date
        and c.scheduled_price_per_1m_in is not None
        and c.scheduled_price_per_1m_out is not None
        and effective_date >= date.fromisoformat(c.scheduled_price_cliff_date)
    ):
        p_in = c.scheduled_price_per_1m_in
        p_out = c.scheduled_price_per_1m_out
    if flex_or_batch:
        p_in *= 0.5
        p_out *= 0.5
    cached = min(max(0, tokens_in), max(0, cached_tokens_in))
    fresh = max(0, tokens_in) - cached
    return (fresh / 1e6) * p_in + (cached / 1e6) * (0.05 * p_in) + (tokens_out / 1e6) * p_out


__all__ = [
    "AdapterType",
    "VerificationStatus",
    "ModelCapability",
    "MODEL_REGISTRY",
    "MODELOS_NAO_VERIFICADOS",
    "MODELOS_RETIRADOS",
    "ESFORCOS_OPENAI_VALIDOS",
    "CORRECOES_APLICADAS",
    "get",
    "custo_estimado",
    "modelos_nao_autorizados",
]
