import Link from 'next/link';
import type { Metadata } from 'next';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { ROUTES } from '@/constants/routes';
import { ENCYCLOPEDIA_CATALOG, FORMAT_QUICK_JUMPS, IMPLEMENTATION_SEALS, type EncyclopediaEntry, type ImplementationStatus } from '@/lib/encyclopedia-catalog';
import { loadEncyclopediaDocument } from '@/lib/encyclopedia';

export const metadata: Metadata = {
  title: 'Enciclopédia Teórica PMev — 17 Obras Canônicas',
  description:
    'Atlas didático-científico do Poker Racional: 11 volumes progressivos (PKO, Mystery Bounty, Satélites, Reentradas, AQRE, MFG) e 6 tratados, provas formais e contratos reproduzíveis H1–H12.',
};

function EncyclopediaCard({ entry }: Readonly<{ entry: EncyclopediaEntry }>) {
  const readingMinutes = loadEncyclopediaDocument(entry.slug)?.readingMinutes;
  return (
    <GlassPanel className="hover:border-accent-indigo/40 flex h-full flex-col justify-between rounded-2xl border-white/10 p-6 transition-all duration-300 hover:bg-slate-900/60">
      <div>
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <span className="border-accent-indigo/30 bg-accent-indigo/15 text-accent-indigo-light rounded-full border px-3 py-0.5 font-mono text-[10px] font-black tracking-wider uppercase">
            {entry.volumeBadge}
          </span>
          <span className="text-text-muted inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-white/5 px-2.5 py-0.5 font-mono text-[10px] font-bold uppercase">
            <i className="fa-solid fa-shield-halved text-[9px]" aria-hidden="true" />
            <span>{IMPLEMENTATION_SEALS[entry.implementationStatus].label}</span>
            <span className="sr-only">: {IMPLEMENTATION_SEALS[entry.implementationStatus].hint}</span>
          </span>
          {readingMinutes !== undefined && (
            <span className="text-text-dim flex items-center gap-1.5 font-mono text-[11px]">
              <i className="fa-solid fa-clock text-[10px]" aria-hidden="true" />
              {readingMinutes} min
            </span>
          )}
        </div>

        <h3 className="m-0 mb-2 text-lg font-black tracking-tight text-white">{entry.title}</h3>
        <p className="text-text-muted m-0 mb-4 text-sm leading-relaxed">{entry.subtitle}</p>

        <div className="mb-4 flex flex-wrap gap-1.5">
          {entry.topics.map((topic) => (
            <span
              key={topic}
              className="text-text-muted rounded-md border border-white/10 bg-white/5 px-2 py-0.5 font-mono text-[10px]"
            >
              {topic}
            </span>
          ))}
        </div>
      </div>

      <div className="flex flex-wrap items-center justify-between gap-3 border-t border-white/5 pt-4">
        <Link
          href={`${ROUTES.ENCICLOPEDIA}/${entry.slug}`}
          className="text-accent-indigo-light inline-flex items-center gap-2 text-xs font-black tracking-widest uppercase transition-all hover:gap-3 hover:text-white"
        >
          <span>Ler Obra Completa</span>
          <i className="fa-solid fa-arrow-right text-[10px]" aria-hidden="true" />
        </Link>
        <Link
          href={entry.relatedLabHref}
          className="text-text-dim inline-flex items-center gap-1.5 font-mono text-[10px] uppercase transition-colors hover:text-emerald-300"
        >
          <i className="fa-solid fa-flask-vial text-[10px]" aria-hidden="true" />
          <span>Simular</span>
        </Link>
      </div>
    </GlassPanel>
  );
}

export default function EnciclopediaIndexPage() {
  const volumes = ENCYCLOPEDIA_CATALOG.filter((e) => e.group === 'enciclopedia');
  const treatises = ENCYCLOPEDIA_CATALOG.filter((e) => e.group === 'tratados');
  const totalMinutes = ENCYCLOPEDIA_CATALOG.reduce(
    (sum, e) => sum + (loadEncyclopediaDocument(e.slug)?.readingMinutes ?? 0),
    0,
  );

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Enciclopédia Teórica PMev"
        subtitle={`Obra canônica completa de Raphael Vitoi: ${volumes.length} volumes progressivos e ${treatises.length} tratados/provas formais lidos diretamente da fonte científica (SSOT), sem redundância editorial.`}
        category="Atlas Científico & Didático"
        icon="fa-book-journal-whills"
      />

      <div className="sota-container flex flex-col gap-12 py-10 md:py-16">
        {/* Corpus Telemetry Strip */}
        <section aria-label="Sumário do acervo enciclopédico">
          <div className="grid grid-cols-2 gap-4 sm:grid-cols-4">
            <GlassPanel className="border-white/10 p-5">
              <span className="text-text-muted block font-mono text-[10px] uppercase">Obras Publicadas (SSOT)</span>
              <span className="mt-1 block text-2xl font-black text-white">{ENCYCLOPEDIA_CATALOG.length}</span>
            </GlassPanel>
            <GlassPanel className="border-white/10 p-5">
              <span className="text-text-muted block font-mono text-[10px] uppercase">Enciclopédia Progressiva</span>
              <span className="mt-1 block text-2xl font-black text-white">{volumes.length} Volumes</span>
            </GlassPanel>
            <GlassPanel className="border-white/10 p-5">
              <span className="text-text-muted block font-mono text-[10px] uppercase">Tratados, Provas & Specs</span>
              <span className="mt-1 block text-2xl font-black text-white">{treatises.length} Obras</span>
            </GlassPanel>
            <GlassPanel className="border-white/10 p-5">
              <span className="text-text-muted block font-mono text-[10px] uppercase">Tempo Total de Leitura</span>
              <span className="mt-1 block text-2xl font-black text-emerald-200">{totalMinutes} min</span>
            </GlassPanel>
          </div>
        </section>

        {/* Legenda dos selos de implementacao (7C) */}
        <section aria-label="Legenda dos selos de implementacao">
          <ul className="text-text-muted m-0 flex list-none flex-wrap gap-x-6 gap-y-2 p-0 font-mono text-[10px] uppercase">
            {(Object.keys(IMPLEMENTATION_SEALS) as ImplementationStatus[]).map((status) => (
              <li key={status} className="flex items-center gap-2">
                <span className="rounded-full border border-white/15 bg-white/5 px-2 py-0.5 font-bold text-white">
                  {IMPLEMENTATION_SEALS[status].label}
                </span>
                <span className="normal-case">{IMPLEMENTATION_SEALS[status].hint}</span>
              </li>
            ))}
          </ul>
        </section>

        {/* Epistemic Boundary Banner */}
        <GlassPanel className="border-l-accent-amber border-l-4 border-white/10 p-6">
          <div className="flex flex-col gap-2 sm:flex-row sm:items-start sm:justify-between">
            <div className="space-y-1">
              <div className="flex items-center gap-2 font-mono text-xs font-bold text-amber-200 uppercase">
                <i className="fa-solid fa-shield-halved text-xs" aria-hidden="true" />
                <span>Fronteira Epistemológica & Fonte Única (SSOT)</span>
              </div>
              <p className="text-text-muted m-0 text-sm leading-relaxed">
                Cada página abaixo renderiza diretamente o documento mestre em <code className="text-white">docs/</code>{' '}
                (zero duplicação). Proposta teórica autoral, provas analíticas em forma fechada e contratos empíricos{' '}
                <strong className="text-white">H1–H12</strong> estão separados explicitamente. Nota de transparência: os
                Arcos 11–12 ainda não foram redigidos no repositório.
              </p>
            </div>
            <div className="flex flex-wrap gap-2">
              <Link
                href={ROUTES.BENCHMARK_PMEV}
                className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex shrink-0 items-center gap-2 rounded-full border border-white/15 px-4 py-2 font-mono text-[11px] text-white uppercase transition-colors"
              >
                <i className="fa-solid fa-chart-column text-[11px]" aria-hidden="true" />
                <span>Benchmark Público (PT/EN)</span>
              </Link>
              <Link
                href={ROUTES.BIBLIOTECA}
                className="text-text-muted inline-flex shrink-0 items-center gap-2 rounded-full border border-white/10 bg-white/5 px-4 py-2 font-mono text-[11px] uppercase transition-colors hover:bg-white/10 hover:text-white"
              >
                <i className="fa-solid fa-book-open text-[11px]" aria-hidden="true" />
                <span>Explorar Toda a Biblioteca</span>
              </Link>
            </div>
          </div>
        </GlassPanel>

        {/* Format Quick Jumps */}
        <section aria-label="Navegação rápida por formato de torneio" className="space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
              Mapa por Formato & Especialidade
            </h2>
            <span className="text-text-dim font-mono text-xs uppercase">1-Clique ao Volume Exato</span>
          </div>
          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
            {FORMAT_QUICK_JUMPS.map((jump) => (
              <Link
                key={jump.format}
                href={`${ROUTES.ENCICLOPEDIA}/${jump.slug}`}
                className="group hover:border-accent-indigo/50 flex flex-col justify-between rounded-xl border border-white/10 bg-slate-950/60 p-4 transition-all hover:bg-slate-900/70"
              >
                <div className="mb-2 flex items-center justify-between gap-2">
                  <span className="text-sm font-black text-white uppercase group-hover:text-indigo-200">
                    {jump.format}
                  </span>
                  <span className="border-accent-indigo/30 bg-accent-indigo/15 text-accent-indigo-light rounded-full border px-2 py-0.5 font-mono text-[10px] font-bold">
                    {jump.badge}
                  </span>
                </div>
                <p className="text-text-muted m-0 text-xs leading-relaxed">{jump.summary}</p>
              </Link>
            ))}
          </div>
        </section>

        {/* Section 1: 11 Volumes */}
        <section aria-label="Enciclopédia Progressiva em 11 Volumes" className="space-y-5">
          <div className="border-b border-white/10 pb-3">
            <h2 className="m-0 text-2xl font-black tracking-tight text-white uppercase">
              I. Enciclopédia Teórica PMev (Volumes I–XI)
            </h2>
            <p className="text-text-muted m-0 mt-1 text-sm">
              Da fundamentação não-ergódica em MTTs padrão às matrizes de PKO, Mystery Bounty, Mystery PKO, Satélites e
              Deep CFR.
            </p>
          </div>
          <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
            {volumes.map((entry) => (
              <EncyclopediaCard key={entry.slug} entry={entry} />
            ))}
          </div>
        </section>

        {/* Section 2: 6 Treatises & Formal Proofs */}
        <section aria-label="Tratados, Provas Formais e Contratos Científicos" className="space-y-5">
          <div className="border-b border-white/10 pb-3">
            <h2 className="m-0 text-2xl font-black tracking-tight text-white uppercase">
              II. Tratados, Provas Formais & Contratos Científicos
            </h2>
            <p className="text-text-muted m-0 mt-1 text-sm">
              Arquitetura em 6 camadas, os 10 teoremas canônicos, derivação do Teto do River e contratos reproduzíveis
              de evidência.
            </p>
          </div>
          <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
            {treatises.map((entry) => (
              <EncyclopediaCard key={entry.slug} entry={entry} />
            ))}
          </div>
        </section>
      </div>
    </div>
  );
}
