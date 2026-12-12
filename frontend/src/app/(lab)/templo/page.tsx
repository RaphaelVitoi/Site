import Link from 'next/link';
import type { Metadata } from 'next';
import { EngineCapabilitiesPanel } from '@/components/analytics/EngineCapabilitiesPanel';
import { TemploHubNavbar } from '@/components/analytics/TemploHubNavbar';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { ROUTES } from '@/constants/routes';

export const metadata: Metadata = {
  title: 'Templo SOTA — Central de Inteligência & Operações',
  description:
    'Central unificada de telemetria EV, Oráculo multimodal Gemma, System-1 Laya, Cascata S1 A/B, painel AGN e documentos operacionais.',
};

interface TemploModuleCard {
  readonly href: string;
  readonly title: string;
  readonly badge: string;
  readonly desc: string;
  readonly glossario: string;
  readonly icon: string;
  readonly accentClass: string;
}

const TEMPLO_MODULES: readonly TemploModuleCard[] = [
  {
    href: ROUTES.TEMPLO.ANALYTICS,
    title: 'Panóptico (EV)',
    badge: 'Analytics & Telemetry',
    desc: 'Telemetria avançada de decisões, EV loss, heatmap espacial de mesas e auditoria preditiva.',
    glossario:
      'Painel que observa as decisões: telemetria, perda de EV (valor esperado) e auditoria preditiva das mesas.',
    icon: 'fa-chart-pie',
    accentClass: 'text-accent-indigo border-accent-indigo/30 bg-accent-indigo/10',
  },
  {
    href: ROUTES.TEMPLO.GEMMA,
    title: 'Oráculo (Gemma)',
    badge: 'Multimodal Local',
    desc: 'Terminal conversacional com modelos locais Gemma, voz neural TTS e síntese contextual.',
    glossario: 'Conversa com os modelos locais Gemma — multimodal, com voz neural — para analisar spots.',
    icon: 'fa-brain',
    accentClass: 'text-accent-violet border-accent-violet/30 bg-accent-violet/10',
  },
  {
    href: ROUTES.TEMPLO.LAYA,
    title: 'Laya S1 (Solvers)',
    badge: 'System-1 Multilingual',
    desc: 'Ponte visual entre o codificador System-1 Laya Multilingual e os motores CFR+, TimesFM e Pluribus.',
    glossario: 'System-1 Laya: a camada rápida de inferência que alimenta os motores CFR+, TimesFM e Pluribus.',
    icon: 'fa-microchip',
    accentClass: 'text-accent-cyan border-accent-cyan/30 bg-accent-cyan/10',
  },
  {
    href: ROUTES.TEMPLO.MENTE_COLETIVA,
    title: 'Mente Coletiva (RAG)',
    badge: 'RAG + Laya Predict',
    desc: 'Consulta semântica multipersona (Oráculo, Vilão, IA Dealer e Psicólogo) e inferência direta System-1.',
    glossario:
      'Busca semântica (RAG) multipersona — Oráculo, Vilão, IA Dealer e Psicólogo — com inferência System-1 direta.',
    icon: 'fa-brain',
    accentClass: 'text-accent-indigo border-accent-indigo/30 bg-accent-indigo/10',
  },
  {
    href: ROUTES.TEMPLO.S1_CASCADE,
    title: 'Cascata S1 (A/B)',
    badge: 'Bench & Conformal',
    desc: 'Bancada de homologação A/B entre Laya mmBERT, vegaml-0.8b, Gemini Decision e professores Qwen.',
    glossario:
      'Bancada comparativa A/B entre modelos System-1 (Laya mmBERT, vegaml, Gemini Decision) e professores Qwen.',
    icon: 'fa-tower-broadcast',
    accentClass: 'text-accent-amber border-accent-amber/30 bg-accent-amber/10',
  },
  {
    href: ROUTES.DASHBOARD,
    title: 'Telemetria (AGN)',
    badge: 'Cockpit Privado',
    desc: 'Saúde operacional, estado dos pools de chaves, fila de processos e orquestração em tempo real.',
    glossario:
      'Cockpit privado de operação: saúde dos pools de chaves, fila de processos e orquestração em tempo real.',
    icon: 'fa-satellite-dish',
    accentClass: 'text-accent-emerald border-accent-emerald/30 bg-accent-emerald/10',
  },
  {
    href: ROUTES.DASHBOARD_FILES,
    title: 'Documentos (Files)',
    badge: 'Acervo Workspace',
    desc: 'Navegador e editor de documentos, relatórios e artefatos markdown conectados ao backend Nexus.',
    glossario: 'Acervo do workspace: navegador e editor de documentos e relatórios conectado ao backend.',
    icon: 'fa-folder-open',
    accentClass: 'text-accent-rose border-accent-rose/30 bg-accent-rose/10',
  },
];

export default function TemploRootPage() {
  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Templo SOTA"
        subtitle="Central unificada de telemetria, oráculos locais, cascata System-1 e operações do ecossistema Poker Racional."
        category="Hub de Inteligência"
        icon="fa-compass"
      />

      <TemploHubNavbar />

      <div className="sota-container flex flex-col gap-12">
        <section aria-label="Módulos do Templo SOTA">
          <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
            {TEMPLO_MODULES.map((mod) => (
              <Link key={mod.href} href={mod.href} className="group block focus:outline-none">
                <GlassPanel className="hover:border-accent-indigo/40 flex h-full flex-col justify-between rounded-2xl border-white/10 p-6 transition-all duration-300 group-hover:-translate-y-1 hover:bg-slate-900/60">
                  <div>
                    <div className="mb-4 flex items-center justify-between gap-3">
                      <div
                        className={`flex h-11 w-11 items-center justify-center rounded-xl border ${mod.accentClass}`}
                      >
                        <i className={`fa-solid ${mod.icon} text-base`} aria-hidden="true" />
                      </div>
                      <span className="text-text-muted rounded-full border border-white/10 bg-white/5 px-2.5 py-1 font-mono text-[10px] font-bold tracking-wider uppercase">
                        {mod.badge}
                      </span>
                    </div>
                    <h2 className="group-hover:text-accent-indigo-light mb-2 text-lg font-black tracking-tight text-white uppercase transition-colors">
                      {mod.title}
                    </h2>
                    <p className="text-text-muted text-sm leading-relaxed">{mod.desc}</p>
                  </div>

                  <div className="mt-6 flex items-center justify-between border-t border-white/5 pt-4">
                    <span className="text-accent-indigo-light flex items-center gap-2 text-xs font-black tracking-widest uppercase transition-all group-hover:gap-3">
                      <span>Abrir Módulo</span>
                      <i className="fa-solid fa-arrow-right text-[10px]" aria-hidden="true" />
                    </span>
                  </div>
                </GlassPanel>
              </Link>
            ))}
          </div>
        </section>

        <section aria-label="Glossário dos módulos do Templo">
          <h2 className="mb-4 text-sm font-black tracking-widest text-white uppercase">Glossário dos módulos</h2>
          <dl className="grid grid-cols-1 gap-x-8 gap-y-3 md:grid-cols-2">
            {TEMPLO_MODULES.map((mod) => (
              <div key={mod.href} className="border-t border-white/5 pt-3">
                <dt className="font-bold text-white">{mod.title}</dt>
                <dd className="text-text-muted mt-1 text-sm leading-relaxed">{mod.glossario}</dd>
              </div>
            ))}
          </dl>
        </section>

        <EngineCapabilitiesPanel />
      </div>
    </div>
  );
}
