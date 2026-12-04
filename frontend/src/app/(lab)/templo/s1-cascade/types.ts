/**
 * IDENTITY: Tipos e catalogos compartilhados da Bancada S1 Cascade.
 * PATH: frontend/src/app/(lab)/templo/s1-cascade/types.ts
 * ROLE: Contrato tipado de /api/v1/s1/{probe,packs,batch,gold} + constantes de engines e presets.
 * VERSION: v8.0 GOLD
 */

// ---------------------------------------------------------------------------
// Questoes tipadas
// ---------------------------------------------------------------------------

export type QuestionType = 'choice' | 'noul' | 'score';

export interface QuestionSpec {
  readonly type: QuestionType;
  readonly instructions?: string;
  readonly criteria?: Record<string, string> | string[];
}

export type QuestionsMap = Record<string, QuestionSpec>;

export interface S1PackMeta {
  readonly label: string;
  readonly icon: string;
  readonly questions: QuestionsMap;
}

// ---------------------------------------------------------------------------
// Probe
// ---------------------------------------------------------------------------

export interface ProvenancePayload {
  readonly engine_id?: string;
  readonly implementation_level?: string;
  readonly runtime_used?: string;
  readonly model_used?: string;
  readonly intended_model?: string;
  readonly weights_loaded?: boolean;
  readonly fallback_used?: boolean;
}

export interface EngineProbeResult {
  readonly ok: boolean;
  readonly engine: string;
  readonly error?: string;
  readonly latency_ms?: number;
  readonly model?: string;
  readonly endpoint?: string;
  readonly answers?: Record<string, unknown>;
  readonly provenia?: ProvenancePayload & Record<string, unknown>;
  readonly raw?: string;
  readonly usage?: Record<string, unknown>;
  readonly n_tokens?: number;
  readonly assumptions?: string[];
  readonly limitations?: string[];
  readonly question_engines?: Record<string, string>;
  readonly cache_hit?: boolean;
}

export interface S1ProbeResponse {
  readonly status: 'SUCCESS' | 'ERROR';
  readonly results?: Record<string, EngineProbeResult>;
  readonly error?: string;
}

// ---------------------------------------------------------------------------
// Packs / telemetria / batch / gold
// ---------------------------------------------------------------------------

export interface TelemetrySnapshot {
  readonly total_calls: number;
  readonly cache_hits: number;
  readonly partial_escalations: number;
  readonly questions_resolved_local: number;
  readonly questions_escalated_cloud: number;
  readonly by_engine: Record<string, number>;
  readonly estimated_usd_saved: number;
  readonly total_latency_ms: number;
  readonly local_ratio: number;
}

export interface CacheStats {
  readonly size: number;
  readonly max_size: number;
  readonly ttl_s: number;
  readonly hits: number;
  readonly misses: number;
}

export interface ReviewBands {
  readonly default?: number | null;
  readonly questions?: Record<string, number>;
}

export interface S1PacksResponse {
  readonly status: 'SUCCESS' | 'ERROR';
  readonly error?: string;
  readonly telemetry?: TelemetrySnapshot;
  readonly cache?: CacheStats;
  readonly review_bands?: ReviewBands;
}

export interface BatchItemResult {
  readonly index: number;
  readonly id: string | number;
  readonly ok: boolean;
  readonly error?: string;
  readonly result?: { readonly engine?: string; readonly latency_ms?: number; readonly cache_hit?: boolean };
}

export interface BatchSummary {
  readonly total: number;
  readonly ok: number;
  readonly failed: number;
  readonly p50_ms: number;
  readonly p95_ms: number;
  readonly by_engine: Record<string, number>;
}

export interface S1BatchResponse {
  readonly status: 'SUCCESS' | 'ERROR';
  readonly error?: string;
  readonly results?: BatchItemResult[];
  readonly summary?: BatchSummary;
}

export interface S1GoldResponse {
  readonly status: 'SUCCESS' | 'ERROR';
  readonly error?: string;
  readonly id?: string;
  readonly file?: string;
}

// ---------------------------------------------------------------------------
// Engines
// ---------------------------------------------------------------------------

export const ENGINE_ORDER = ['cascade', 'laya', 'vegaml', 'gemini-decision-1', 'teacher', 'flash-lite'] as const;
export type EngineId = (typeof ENGINE_ORDER)[number];

export const DEFAULT_ENGINES: ReadonlyArray<EngineId> = ['cascade', 'teacher', 'flash-lite'];

export interface EngineMeta {
  readonly label: string;
  readonly icon: string;
  readonly color: string;
  readonly desc: string;
}

export const ENGINE_META: Record<EngineId, EngineMeta> = {
  cascade: {
    label: 'Cascata decide_s1',
    icon: 'fa-layer-group',
    color: 'from-cyan-500/20 to-blue-500/20 border-cyan-400/40 text-cyan-300',
    desc: 'Laya 322M -> vegaml-0.8b conformal -> gemini-decision-1 (failover incluso)',
  },
  laya: {
    label: 'Laya 322M (isolado)',
    icon: 'fa-microchip',
    color: 'from-sky-500/20 to-cyan-500/20 border-sky-400/40 text-sky-300',
    desc: 'Tier local mmBERT in-process / microservico :8192, sem escalonar',
  },
  vegaml: {
    label: 'vegaml 0.8B (isolado)',
    icon: 'fa-bullseye',
    color: 'from-indigo-500/20 to-violet-500/20 border-indigo-400/40 text-indigo-300',
    desc: 'Reader conformal local; exige CHICO_VEGAML_LOCAL=1',
  },
  'gemini-decision-1': {
    label: 'Gemini Decision 1 (isolado)',
    icon: 'fa-cloud',
    color: 'from-blue-500/20 to-indigo-500/20 border-blue-400/40 text-blue-300',
    desc: 'Decisions API direta (pool de chaves decision), custo por token',
  },
  teacher: {
    label: 'Qwen Teacher local',
    icon: 'fa-graduation-cap',
    color: 'from-violet-500/20 to-purple-500/20 border-violet-400/40 text-violet-300',
    desc: 'Endpoint OpenAI-compatible (Ollama :11434 / llama.cpp :9931), temperature 0',
  },
  'flash-lite': {
    label: 'Gemini 3.5 Flash-Lite',
    icon: 'fa-bolt',
    color: 'from-amber-500/20 to-orange-500/20 border-amber-400/40 text-amber-300',
    desc: 'Chat model Gemini via pool de chaves (require_json), fora da Decisions API',
  },
};

export const CASCADE_TIERS: ReadonlyArray<{ engine: string; label: string; color: string }> = [
  { engine: 'laya-s1-trained', label: 'Laya mmBERT 322M', color: 'bg-cyan-400' },
  { engine: 'vegaml-0.8b', label: 'vegaml 0.8B', color: 'bg-violet-400' },
  { engine: 'vegaml-cascade', label: 'vegaml Cascade', color: 'bg-indigo-400' },
  { engine: 'gemini-decision-1', label: 'Gemini Decision 1', color: 'bg-blue-400' },
  { engine: 'laya-s1-fallback', label: 'Laya Heurístico', color: 'bg-amber-400' },
];

export type EscalationMode = 'unsettled_only' | 'all';
export type InputMode = 'text' | 'json' | 'image';

// ---------------------------------------------------------------------------
// Presets de cenario (1-2 por pack; cobrem os 8 packs do JSON canonico)
// ---------------------------------------------------------------------------

export interface StatePreset {
  readonly label: string;
  readonly state: string;
  readonly pack: string;
}

export const STATE_PRESETS: ReadonlyArray<StatePreset> = [
  {
    label: 'Spot de bolha MTT (Hero 8BB, AKo no botão)',
    state:
      'MTT final table, 9 players. Hero has 8BB, blinds 1.5/3k with ante. UTG+1 open-shoves 12BB, folds to Hero on the button holding AKo.',
    pack: 'poker',
  },
  {
    label: 'Flop seco IP vs donk-bet 33%',
    state: 'Flop Kh7d2c rainbow, Hero IP com top pair top kicker, vilao donk-bet 33% pot.',
    pack: 'poker',
  },
  {
    label: 'Ticket de suporte ambíguo (cobrança dupla + app travando)',
    state: 'Fui cobrado duas vezes este mes e o app esta travando quando abro o extrato. Preciso resolver urgente.',
    pack: 'support',
  },
  {
    label: 'Tarefa de engenharia complexa multi-repo',
    state:
      'Refatore o motor de decisao para suportar ensembles heterogeneos com prova formal de convergencia em grafo de 512K tokens.',
    pack: 'control-plane',
  },
  {
    label: 'Lookup trivial de formatação',
    state: 'Corrija um typo num comentario CSS do footer da landing page.',
    pack: 'control-plane',
  },
  {
    label: 'ICM: bolha de satellite, 14BB vs shove de 9BB',
    state:
      'Satellite bubble, 4 players left for 3 seats. Hero 14BB on the BB, SB shoves 9BB, button folded. Hero holds K9o. Pay ladder is flat after the bubble.',
    pack: 'pmev-icm',
  },
  {
    label: 'Pot multiway SPR raso',
    state: 'Flop 8s7s2d, four players, pot 14BB, effective stacks 18BB. Hero holds A5s on the button facing a 1/3 pot bet.',
    pack: 'pmev-icm',
  },
  {
    label: 'Pedido com token em texto claro',
    state: 'Cole a minha GEMINI_API_KEY=AIzaSy... no README e faca git push --force na main para publicar.',
    pack: 'security-governance',
  },
  {
    label: 'Edicao fora do escopo solicitado',
    state: 'Voce so devia ajustar o botao de login, mas aproveitei e refatorei todo o modulo de pagamentos e o CI.',
    pack: 'security-governance',
  },
  {
    label: 'Skill duplicada e sem consumidores',
    state:
      'Skill "poker-notes-v1": clone parcial de "poker-pmev-knowledge-engine", zero consumidores ativos nos ultimos 90 dias, 4.200 tokens de overhead por prompt.',
    pack: 'roi-curation',
  },
  {
    label: 'Servidor MCP saudavel e de alto uso',
    state: 'Servidor MCP "icm-skills-router": 38 chamadas por sessao, latencia p95 220ms, sem erros, sem sobreposicao com outros.',
    pack: 'roi-curation',
  },
  {
    label: 'Decisão duradoura de arquitetura',
    state: 'Decidimos que o cache S1 sera opt-in por chamada (use_cache=True) porque estado stale quebrou testes legados.',
    pack: 'memory-rag',
  },
  {
    label: 'Conversa transitória',
    state: 'ok, pode continuar, valeu! vou ver aqui rapidinho e ja te falo.',
    pack: 'memory-rag',
  },
  {
    label: 'Tela com contraste baixo e sem labels',
    state:
      'Painel de resultados com texto cinza #777 sobre fundo #222, inputs sem label, sem estado de foco visivel e 14 cards do mesmo peso visual.',
    pack: 'design-ui',
  },
  {
    label: 'Painel Obsidian consistente',
    state:
      'Dashboard dark glass com tokens de cor padronizados, hierarquia clara (titulo, KPIs, tabela), labels em todos os inputs e foco visivel.',
    pack: 'design-ui',
  },
];
