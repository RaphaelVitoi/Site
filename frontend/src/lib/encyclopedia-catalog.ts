export type EncyclopediaGroup = 'enciclopedia' | 'tratados';
export type EpistemicScope = 'theoretical-framework' | 'formal-proof' | 'empirical-contract';
export type ImplementationStatus = 'implemented' | 'empirical-validated' | 'theoretical';

/**
 * Selos de implementacao (7C): medem se o objeto central da obra existe como
 * modulo executavel. Sao ortogonais ao `epistemicScope` (que descreve a
 * natureza da afirmacao, nao a existencia de codigo).
 */
export const IMPLEMENTATION_SEALS: Record<ImplementationStatus, { readonly label: string; readonly hint: string }> = {
  implemented: {
    label: 'Implementado',
    hint: 'Módulo executável real do objeto central no repositório.',
  },
  'empirical-validated': {
    label: 'Validado empiricamente',
    hint: 'Implementado com evidência empírica medida.',
  },
  theoretical: {
    label: 'Teórico',
    hint: 'Formulação/documento sem módulo executável próprio.',
  },
};

export interface EncyclopediaEntry {
  readonly slug: string;
  readonly title: string;
  readonly shortTitle: string;
  readonly subtitle: string;
  readonly group: EncyclopediaGroup;
  readonly volumeBadge: string;
  readonly sourceRelPath: string;
  readonly topics: readonly string[];
  readonly formatTags: readonly string[];
  readonly estimatedMinutes: number;
  readonly relatedLabHref: string;
  readonly relatedLabLabel: string;
  readonly epistemicScope: EpistemicScope;
  /** Selo de implementacao medido (Argus, req_03d4989ca44d); nao substitui epistemicScope. */
  readonly implementationStatus: ImplementationStatus;
  /** Caminho de evidencia do selo (path[:linha]). */
  readonly implementationEvidence?: string;
}

export interface FormatQuickJump {
  readonly format: string;
  readonly summary: string;
  readonly slug: string;
  readonly badge: string;
}

export const ENCYCLOPEDIA_CATALOG: readonly EncyclopediaEntry[] = [
  {
    slug: 'enciclopedia-teorica-pmev',
    title: 'Enciclopédia Teórica da Perspectiva Matemática (PMev)',
    shortTitle: 'Consolidação Integral (Vol. I)',
    subtitle:
      'Síntese científica completa em 11 volumes: formalismo POSG, Reverse Plackett-Luce, Teoria de Opções Reais, Ponte Janda-Vitoi e Ledger H1–H12.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. I · Consolidação',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Enciclopedia_Teorica_PMev_Vitoi.md',
    topics: ['POSG', 'Nesting Formal', 'Opções Reais', 'Ponte Janda-Vitoi', 'H1–H12'],
    formatTags: ['MTT Padrão'],
    estimatedMinutes: 18,
    relatedLabHref: '/simulador?cenario=icmev-puro',
    relatedLabLabel: 'Abrir Simulador Mestre',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/enciclopedia/Enciclopedia_Teorica_PMev_Vitoi.md',
  },
  {
    slug: 'arco-01-nao-ergodicidade-e-mean-field-games',
    title: 'Arco 01 — Não-Ergodicidade, Jump-Diffusion e Mean Field Games',
    shortTitle: 'Arco 01 · Não-Ergodicidade & MFG',
    subtitle:
      'Média temporal vs média de espaço, difusão com saltos de Poisson, sistema McKean-Vlasov, métrica de Fisher e AQRE.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. II · Arco 01/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_01_12.md',
    topics: ['Não-Ergodicidade', 'McKean-Vlasov', 'Fisher', 'AQRE', 'CPT'],
    formatTags: ['MTT Padrão'],
    estimatedMinutes: 8,
    relatedLabHref: '/simulador?cenario=paradoxo',
    relatedLabLabel: 'Simular Dinâmica de Stacks',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'implemented',
    implementationEvidence: 'engine/pmev_mfg_1d.py',
  },
  {
    slug: 'arco-02-risco-dinamico-table-draw-e-aula-1-2',
    title: 'Arco 02 — Risco Dinâmico de Markov, Table Draw e Aula 1.2',
    shortTitle: 'Arco 02 · Risco Dinâmico & Aula 1.2',
    subtitle:
      'Programação dinâmica com medidas de risco consistentes no tempo, rebalanceamento institucional e evidências pós-flop da Aula 1.2.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. III · Arco 02/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_02_12.md',
    topics: ['Dynamic Risk', 'Table Draw', 'MDA/EDM', 'Aula 1.2'],
    formatTags: ['MTT Padrão'],
    estimatedMinutes: 7,
    relatedLabHref: '/simulador/distorcoes?cenario=icmev-puro',
    relatedLabLabel: 'Explorar Distorções ICM',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'implemented',
    implementationEvidence: 'engine/pmev_aula12_evidence.py',
  },
  {
    slug: 'arco-03-pko-pmev-hjb-e-bregman',
    title: 'Arco 03 — Torneios PKO, Equação HJB e Divergência de Bregman',
    shortTitle: 'Arco 03 · PKO-PMev & HJB',
    subtitle:
      'Soluções de viscosidade com fronteira livre de eliminação, álgebra matricial de bounties progressivos e dinâmica de réplica.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. IV · Arco 03/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_03_12.md',
    topics: ['PKO', 'Bounty Factor', 'HJB', 'Bregman'],
    formatTags: ['PKO'],
    estimatedMinutes: 8,
    relatedLabHref: '/simulador?cenario=bully',
    relatedLabLabel: 'Simular Pressão PKO no Motor Mestre',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'implemented',
    implementationEvidence: 'engine/math_sota.py',
  },
  {
    slug: 'arco-04-pacto-silencioso-e-entropia-de-shannon',
    title: 'Arco 04 — Pacto Silencioso, Equilíbrios Correlacionados e Entropia',
    shortTitle: 'Arco 04 · Pacto Silencioso & Entropia',
    subtitle:
      'Validação estatística fora da amostra, teorema da evitação mútua entre Chip Leaders e termodinâmica informacional em árvores.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. V · Arco 04/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_04_12.md',
    topics: ['Pacto Silencioso', 'Entropia de Shannon', 'OOS', 'AQRE'],
    formatTags: ['MTT Padrão'],
    estimatedMinutes: 7,
    relatedLabHref: '/simulador/distorcoes?cenario=pacto',
    relatedLabLabel: 'Testar Pacto CL vs Vice-CL',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/enciclopedia/Arco_04_12.md',
  },
  {
    slug: 'arco-05-predicao-conformal-mdf-e-tsallis-qre',
    title: 'Arco 05 — Predição Conformal, Subversão Contínua da MDF e Tsallis q-QRE',
    shortTitle: 'Arco 05 · Conformal, MDF & q-QRE',
    subtitle:
      'Cobertura não-paramétrica finitária de risco, jogos diferenciais em grafos de mesa, Teto de Equidade contínuo e entropia não-extensiva.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. VI · Arco 05/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_05_12.md',
    topics: ['Conformal Risk Control', 'MDF', 'Teto River', 'Tsallis q-QRE'],
    formatTags: ['MTT Padrão'],
    estimatedMinutes: 7,
    relatedLabHref: '/simulador/canonico?cenario=agonia',
    relatedLabLabel: 'Abrir Lab Canônico & Janda MDF',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/enciclopedia/Arco_05_12.md',
  },
  {
    slug: 'arco-06-mystery-bounty-qvi-e-wasserstein',
    title: 'Arco 06 — Mystery Bounty (MB-PMev), QVI e Transporte Ótimo de Wasserstein',
    shortTitle: 'Arco 06 · Mystery Bounty & Wasserstein',
    subtitle:
      'Álgebra matricial de envelopes aleatórios no ITM, controle estocástico impulsivo e distância de Wasserstein entre distribuições de stacks.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. VII · Arco 06/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_06_12.md',
    topics: ['Mystery Bounty', 'Wasserstein', 'QVI', 'Saliência BGS'],
    formatTags: ['Mystery Bounty'],
    estimatedMinutes: 7,
    relatedLabHref: '/simulador/distorcoes?cenario=batata',
    relatedLabLabel: 'Inspecionar Assimetrias de Stack',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/enciclopedia/Arco_06_12.md',
  },
  {
    slug: 'arco-07-dro-staking-e-arquetipos-clinicos',
    title: 'Arco 07 — Otimização Robusta (DRO), Staking e 5 Arquétipos Clínicos',
    shortTitle: 'Arco 07 · DRO, Staking & Arquétipos',
    subtitle:
      'Decisão sob ambiguidade de modelo, conservação simplética, microeconomia de contratos/cavalagem e matriz dos 5 arquétipos de risco.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. VIII · Arco 07/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_07_12.md',
    topics: ['DRO', 'Staking', 'Backing', '5 Arquétipos'],
    formatTags: ['Staking & Carreira'],
    estimatedMinutes: 8,
    relatedLabHref: '/templo/analytics?cenario=especulacao',
    relatedLabLabel: 'Explorar Panóptico EV',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/enciclopedia/Arco_07_12.md',
  },
  {
    slug: 'arco-08-mystery-pko-skorokhod-e-antevisao',
    title: 'Arco 08 — Mystery PKO Híbrido, Skorokhod no Simplex e Antevisão',
    shortTitle: 'Arco 08 · Mystery PKO & Antevisão',
    subtitle:
      'Controle estocástico singular no simplex de fichas, dinâmica evolutiva de formatos híbridos Mystery+PKO e axiomatização da Antevisão.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. IX · Arco 08/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_08_12.md',
    topics: ['Mystery PKO', 'Skorokhod', 'Replicador', 'Antevisão'],
    formatTags: ['Mystery PKO'],
    estimatedMinutes: 7,
    relatedLabHref: '/simulador?cenario=ameaca',
    relatedLabLabel: 'Calibrar Antevisão no Simulador',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/enciclopedia/Arco_08_12.md',
  },
  {
    slug: 'arco-09-satelites-epstein-zin-e-renyi',
    title: 'Arco 09 — Satélites, Utilidade Recursiva Epstein-Zin e Divergência de Rényi',
    shortTitle: 'Arco 09 · Satélites & Epstein-Zin',
    subtitle:
      'Álgebra matricial para premiações flat de vagas idênticas (satélites), separação temporal de aversão ao risco e subgame solving em DAGs.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. X · Arco 09/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_09_12.md',
    topics: ['Satélites', 'Payout Flat', 'Epstein-Zin', 'Rényi', 'DAGs'],
    formatTags: ['Satélites'],
    estimatedMinutes: 7,
    relatedLabHref: '/simulador/distorcoes?cenario=lama',
    relatedLabLabel: 'Analisar Pressão Extrema de Bolha',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/enciclopedia/Arco_09_12.md',
  },
  {
    slug: 'arco-10-reentradas-cones-de-risco-e-deep-cfr',
    title: 'Arco 10 — Reentradas, Cones de Risco Multi-Way e Deep CFR / ReBeL',
    shortTitle: 'Arco 10 · Reentradas & Deep CFR',
    subtitle:
      'Sinalização assimétrica, prova da penalidade quadrática multi-way O(N²), termodinâmica de rebuy/add-on e abstração contínua tipo ReBeL.',
    group: 'enciclopedia',
    volumeBadge: 'Vol. XI · Arco 10/10',
    sourceRelPath: 'docs/research/pmev/enciclopedia/Arco_10_12.md',
    topics: ['Rebuy & Add-on', 'Cones de Risco', 'Multi-way', 'Deep CFR / ReBeL'],
    formatTags: ['Rebuy & Late-Reg'],
    estimatedMinutes: 7,
    relatedLabHref: '/simulador/gto-cfr?cenario=sniper',
    relatedLabLabel: 'Abrir Laboratório GTO / CFR',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'implemented',
    implementationEvidence: 'frontend/src/components/simulator/solver/nashSolver.ts',
  },
  {
    slug: 'arquitetura-estrategica-arcabouco-pmev',
    title: 'Arquitetura Estratégica Unificada — Topologia em 6 Camadas & H1–H12',
    shortTitle: 'Arquitetura 6 Camadas & H1–H12',
    subtitle:
      'Mapa mestre integrando a camada epistemológica, formalismo PMev-0..F, engenharia Python/WASM, solvers HRC, Aula 1.2 e o Ledger das 12 Hipóteses Falsificáveis.',
    group: 'tratados',
    volumeBadge: 'Tratado · 6 Camadas',
    sourceRelPath: 'docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md',
    topics: ['6 Camadas', 'H1–H12', 'Aula 1.2', 'PMev-0..PMev-F'],
    formatTags: ['Provas & H1–H12'],
    estimatedMinutes: 16,
    relatedLabHref: '/simulador/canonico?cenario=chipev',
    relatedLabLabel: 'Testar Heatmap PMev 13×13',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/pmev/ARQUITETURA_ESTRATEGICA_ARCABOUCO_PMEV.md',
  },
  {
    slug: 'tratado-10-teoremas-pmev',
    title: 'Tratado Canônico da PMev — Os 10 Teoremas e Deduções Analíticas',
    shortTitle: 'Tratado · 10 Teoremas PMev',
    subtitle:
      'Não-ergodicidade, parábola da ruína assimétrica, decomposição em 4 camadas cognitivas e os 10 teoremas formais que regem a Perspectiva Matemática.',
    group: 'tratados',
    volumeBadge: 'Tratado · 10 Teoremas',
    sourceRelPath: 'docs/PERSPECTIVA_MATEMATICA_PMEV_MASTER.md',
    topics: ['10 Teoremas', '4 Camadas Cognitivas', 'Ruína Assimétrica'],
    formatTags: ['Provas & H1–H12'],
    estimatedMinutes: 8,
    relatedLabHref: '/simulador?cenario=icmev-puro',
    relatedLabLabel: 'Validar no Simulador Mestre',
    epistemicScope: 'theoretical-framework',
    implementationStatus: 'theoretical',
    implementationEvidence: 'frontend/src/lib/encyclopedia-catalog.ts',
  },
  {
    slug: 'prova-matematica-teto-river',
    title: 'Prova Matemática — O Teto de Equidade no River sob Pressão de ICM',
    shortTitle: 'Prova Formal · Teto do River ICM',
    subtitle:
      'Derivação explícita da equação de indiferença com Bubble Factor, teste de estresse nos 45% e o paradoxo do overbet suicida em Mesa Final.',
    group: 'tratados',
    volumeBadge: 'Prova Formal · River',
    sourceRelPath: 'docs/research/materials/prova_matematica_icm.md',
    topics: ['Equação de Indiferença', 'Bubble Factor', 'Teto 45%', 'Overbet'],
    formatTags: ['Provas & H1–H12'],
    estimatedMinutes: 8,
    relatedLabHref: '/simulador/canonico?cenario=paradoxo',
    relatedLabLabel: 'Calcular MDF & Heatmap PMev',
    epistemicScope: 'formal-proof',
    implementationStatus: 'theoretical',
    implementationEvidence: 'docs/research/materials/prova_matematica_icm.md',
  },
  {
    slug: 'ledger-evidencia-aula-1-2',
    title: 'Ledger de Evidência Científica — Aula 1.2 (HRC Pós-Flop)',
    shortTitle: 'Ledger · Evidência Aula 1.2',
    subtitle:
      'Separação metodológica entre reprodução verificada de 7 pares de nós HRC vs alegações ainda pendentes de árvore exportada e build.',
    group: 'tratados',
    volumeBadge: 'Evidência · Aula 1.2',
    sourceRelPath: 'docs/research/pmev/AULA_1_2_EVIDENCE_LEDGER.md',
    topics: ['HRC Pós-Flop', '7 Pares', 'Reprodutibilidade'],
    formatTags: ['Provas & H1–H12'],
    estimatedMinutes: 4,
    relatedLabHref: '/biblioteca/nos-de-calibragem',
    relatedLabLabel: 'Abrir Nós de Calibração Interativos',
    epistemicScope: 'empirical-contract',
    implementationStatus: 'empirical-validated',
    implementationEvidence: 'docs/research/pmev/AULA_1_2_EVIDENCE_LEDGER.md + engine/pmev_aula12_evidence.py',
  },
  {
    slug: 'especificacao-pmev-v0-1',
    title: 'PMev Spec v0.1 — Contrato Mínimo Reproduzível & Late Registration (H9)',
    shortTitle: 'Spec v0.1 · Contrato & H9',
    subtitle:
      'Contrato operacional de unidades (fichas, BB, USD), baseline recuperável PMev-0 = ICM e parametrização testável da janela de late registration.',
    group: 'tratados',
    volumeBadge: 'Contrato · Spec v0.1',
    sourceRelPath: 'docs/research/pmev/PMEV_SPEC_V0_1.md',
    topics: ['Spec v0.1', 'Late Registration', 'H9', 'Unidades'],
    formatTags: ['Rebuy & Late-Reg', 'Provas & H1–H12'],
    estimatedMinutes: 3,
    relatedLabHref: '/simulador/canonico?cenario=chipev',
    relatedLabLabel: 'Explorar Lab Canônico',
    epistemicScope: 'empirical-contract',
    implementationStatus: 'implemented',
    implementationEvidence: 'engine/pmev_spec.py',
  },
  {
    slug: 'protocolo-experimentos-h3-h4-h8',
    title: 'Protocolo de Experimentos Controlados — Hipóteses H3, H4 e H8',
    shortTitle: 'Protocolo · H3, H4 e H8',
    subtitle:
      'Regras experimentais reproduzíveis, critérios de aprovação/rejeição e rastreabilidade via SHA-256 para validação de drift e risco multi-way.',
    group: 'tratados',
    volumeBadge: 'Protocolo · H3/H4/H8',
    sourceRelPath: 'docs/research/pmev/EXPERIMENTOS_CONTROLADOS_H3_H4_H8.md',
    topics: ['H3', 'H4', 'H8', 'Reprodutibilidade SHA-256'],
    formatTags: ['Provas & H1–H12'],
    estimatedMinutes: 3,
    relatedLabHref: '/templo/analytics?cenario=nodelock-b20',
    relatedLabLabel: 'Abrir Panóptico de Telemetria',
    epistemicScope: 'empirical-contract',
    implementationStatus: 'implemented',
    implementationEvidence: 'engine/pmev_controlled_experiments.py',
  },
];

export const FORMAT_QUICK_JUMPS: readonly FormatQuickJump[] = [
  {
    format: 'MTT Padrão',
    badge: 'Vol. I–III',
    summary: 'POSG, Não-Ergodicidade, Table Draw e Aula 1.2',
    slug: 'enciclopedia-teorica-pmev',
  },
  {
    format: 'PKO',
    badge: 'Arco 03',
    summary: 'Álgebra matricial de bounties progressivos e HJB',
    slug: 'arco-03-pko-pmev-hjb-e-bregman',
  },
  {
    format: 'Mystery Bounty',
    badge: 'Arco 06',
    summary: 'Envelopes no ITM, QVI e transporte ótimo de Wasserstein',
    slug: 'arco-06-mystery-bounty-qvi-e-wasserstein',
  },
  {
    format: 'Mystery PKO',
    badge: 'Arco 08',
    summary: 'Formatos híbridos no simplex e axiomatização da Antevisão',
    slug: 'arco-08-mystery-pko-skorokhod-e-antevisao',
  },
  {
    format: 'Satélites',
    badge: 'Arco 09',
    summary: 'Premiações flat (vagas idênticas) e utilidade Epstein-Zin',
    slug: 'arco-09-satelites-epstein-zin-e-renyi',
  },
  {
    format: 'Rebuy & Late-Reg',
    badge: 'Arco 10 · H9',
    summary: 'Termodinâmica de reentradas, Deep CFR / ReBeL e Spec H9',
    slug: 'arco-10-reentradas-cones-de-risco-e-deep-cfr',
  },
  {
    format: 'Staking & Carreira',
    badge: 'Arco 07',
    summary: 'Contratos de backing, DRO e 5 arquétipos clínicos',
    slug: 'arco-07-dro-staking-e-arquetipos-clinicos',
  },
  {
    format: 'Provas & H1–H12',
    badge: 'Tratados',
    summary: 'Topologia em 6 camadas, 10 teoremas e prova do Teto no River',
    slug: 'arquitetura-estrategica-arcabouco-pmev',
  },
];

export function getEncyclopediaEntry(slug: string): EncyclopediaEntry | undefined {
  return ENCYCLOPEDIA_CATALOG.find((entry) => entry.slug === slug);
}
