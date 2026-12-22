import Link from 'next/link';
import { notFound } from 'next/navigation';
import type { Metadata } from 'next';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import TableOfContents from '@/components/ui/layout/TableOfContents';
import { ROUTES } from '@/constants/routes';
import { ENCYCLOPEDIA_CATALOG, IMPLEMENTATION_SEALS, getEncyclopediaEntry, type EpistemicScope } from '@/lib/encyclopedia-catalog';
import { loadEncyclopediaDocument } from '@/lib/encyclopedia';

export const dynamicParams = false;

interface EncyclopediaSlugPageProps {
  readonly params: Promise<{
    slug: string;
  }>;
}

export function generateStaticParams() {
  return ENCYCLOPEDIA_CATALOG.map((entry) => ({ slug: entry.slug }));
}

export async function generateMetadata({ params }: EncyclopediaSlugPageProps): Promise<Metadata> {
  const { slug } = await params;
  const entry = getEncyclopediaEntry(slug);

  if (!entry) {
    return {
      title: 'Obra não encontrada — Enciclopédia PMev',
      description: 'Volume solicitado não localizado no acervo da Enciclopédia Teórica PMev.',
    };
  }

  return {
    title: entry.title,
    description: entry.subtitle,
    alternates: { canonical: `/biblioteca/enciclopedia/${slug}` },
    openGraph: {
      title: entry.title,
      description: entry.subtitle,
      type: 'article',
      url: `/biblioteca/enciclopedia/${slug}`,
    },
  };
}

const EPISTEMIC_CALLOUT: Record<EpistemicScope, { title: string; body: string }> = {
  'theoretical-framework': {
    title: 'Escopo Epistemológico: Proposta Teórica Autoral',
    body: 'Este volume sistematiza a modelagem matemática autoral da Perspectiva Matemática (PMev) e formula hipóteses estruturais falsificáveis. Validação empírica fora da amostra depende do pipeline de experimentos reproduzíveis H1–H12.',
  },
  'formal-proof': {
    title: 'Escopo Epistemológico: Derivação Analítica sob Premissas Declaradas',
    body: 'As equações deste documento seguem dedução algébrica exata sob as hipóteses explícitas de indiferença de Nash com Bubble Factor em spots polarizados de river.',
  },
  'empirical-contract': {
    title: 'Escopo Epistemológico: Contrato Empírico & Reprodutibilidade',
    body: 'Especifica regras verificáveis, limites de amostra, unidades explícitas e critérios de falseamento/reprovação sem extrapolar evidência além do ledger auditado.',
  },
};

export default async function EncyclopediaSlugPage({ params }: EncyclopediaSlugPageProps) {
  const { slug } = await params;
  const doc = loadEncyclopediaDocument(slug);

  if (!doc) {
    notFound();
  }

  const { entry, content, toc, wordCount, readingMinutes, prev, next } = doc;
  const scopeNotice = EPISTEMIC_CALLOUT[entry.epistemicScope];

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title={entry.title}
        subtitle={entry.subtitle}
        category={entry.volumeBadge}
        icon={entry.group === 'enciclopedia' ? 'fa-book-journal-whills' : 'fa-scroll'}
      />

      <div className="sota-container py-12 md:py-24">
        <div className="flex min-w-0 flex-col gap-8">
          {/* Breadcrumb + Telemetry */}
          <div className="flex flex-col gap-4 border-b border-white/10 pb-5 sm:flex-row sm:items-center sm:justify-between">
            <nav aria-label="Trilha de navegação" className="text-text-muted flex flex-wrap items-center gap-2 text-xs">
              <Link href={ROUTES.BIBLIOTECA} className="hover:text-white">
                Biblioteca
              </Link>
              <i className="fa-solid fa-chevron-right text-[9px] opacity-60" aria-hidden="true" />
              <Link href={ROUTES.ENCICLOPEDIA} className="hover:text-white">
                Enciclopédia PMev
              </Link>
              <i className="fa-solid fa-chevron-right text-[9px] opacity-60" aria-hidden="true" />
              <span className="font-bold text-white">{entry.shortTitle}</span>
            </nav>

            <div className="flex flex-wrap items-center gap-2 font-mono text-[11px]">
              <span className="text-text-muted rounded-full border border-white/10 bg-white/5 px-3 py-1">
                {wordCount.toLocaleString('pt-BR')} palavras · {readingMinutes} min
              </span>
              <span className="rounded-full border border-emerald-400/30 bg-emerald-500/10 px-3 py-1 text-emerald-200">
                SSOT: {entry.sourceRelPath}
              </span>
            </div>
          </div>

          {/* Selo de implementacao (7C) - no topo, antes da fronteira epistemologica */}
          <div className="flex flex-wrap items-center gap-2 font-mono text-[11px]">
            <span className="text-text-muted inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-white/5 px-3 py-1">
              <i className="fa-solid fa-shield-halved text-[10px]" aria-hidden="true" />
              <span className="font-bold text-white uppercase">
                {IMPLEMENTATION_SEALS[entry.implementationStatus].label}
              </span>
              <span>: {IMPLEMENTATION_SEALS[entry.implementationStatus].hint}</span>
            </span>
            {entry.implementationEvidence && (
              <span className="text-text-dim rounded-full border border-white/10 bg-white/5 px-3 py-1">
                Evidência: {entry.implementationEvidence}
              </span>
            )}
          </div>

          {/* Epistemic Scope Notice */}
          <GlassPanel className="border-l-accent-amber border-l-4 border-white/10 p-5">
            <div className="flex items-center gap-2 font-mono text-xs font-bold text-amber-200 uppercase">
              <i className="fa-solid fa-shield-halved text-xs" aria-hidden="true" />
              <span>{scopeNotice.title}</span>
            </div>
            <p className="text-text-muted m-0 mt-1.5 text-sm leading-relaxed">{scopeNotice.body}</p>
          </GlassPanel>

          {/* Document Body */}
          <GlassPanel className="border-l-accent-indigo border-l-4 border-white/10 p-8 sm:p-12 lg:p-16">
            {toc.length > 0 && (
              <details className="group/toc mb-10">
                <summary className="text-text-muted mx-auto flex w-fit cursor-pointer list-none items-center gap-3 text-[0.65rem] font-black tracking-[0.25em] uppercase transition-colors hover:text-white">
                  <i className="fa-solid fa-list-ul text-accent-indigo-light" aria-hidden="true" />
                  <span>Índice do volume</span>
                  <i
                    className="fa-solid fa-chevron-down text-[0.55rem] transition-transform duration-300 group-open/toc:rotate-180"
                    aria-hidden="true"
                  />
                </summary>
                <div className="mt-4">
                  <TableOfContents toc={[...toc]} />
                </div>
              </details>
            )}
            <div className="prose prose-invert max-w-none">
              <SotaMarkdown content={content} demoteHeadings />
            </div>
          </GlassPanel>

          {/* Live Lab Bridge */}
          <GlassPanel className="border-accent-indigo/30 flex flex-col items-start justify-between gap-4 p-6 sm:flex-row sm:items-center">
            <div>
              <span className="text-accent-indigo-light block font-mono text-[10px] font-bold uppercase">
                Ponte Teoria ↔ Simulação
              </span>
              <h2 className="m-0 mt-1 text-base font-black tracking-tight text-white uppercase">
                Experimentar este modelo ao vivo no laboratório
              </h2>
              <p className="text-text-muted m-0 mt-1 text-sm">
                Alterne entre leitura formal e cálculos interativos de Risk Premium, MDF e Heatmap 13×13.
              </p>
            </div>
            <Link
              href={entry.relatedLabHref}
              className="border-accent-indigo/40 bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex shrink-0 items-center gap-2 rounded-full border px-5 py-2.5 text-xs font-black tracking-widest text-white uppercase transition-colors"
            >
              <i className="fa-solid fa-flask-vial text-xs" aria-hidden="true" />
              <span>{entry.relatedLabLabel}</span>
            </Link>
          </GlassPanel>

          {/* Sequential Volume Navigation */}
          <nav aria-label="Navegação entre volumes da enciclopédia" className="grid grid-cols-1 gap-4 sm:grid-cols-3">
            {prev ? (
              <Link
                href={`${ROUTES.ENCICLOPEDIA}/${prev.slug}`}
                className="flex flex-col gap-1 rounded-2xl border border-white/10 bg-slate-950/60 p-4 transition-colors hover:border-white/25 hover:bg-slate-900/70"
              >
                <span className="text-text-dim flex items-center gap-1.5 font-mono text-[10px] uppercase">
                  <i className="fa-solid fa-arrow-left text-[9px]" aria-hidden="true" />
                  <span>Anterior</span>
                </span>
                <span className="text-sm font-bold text-white">{prev.shortTitle}</span>
              </Link>
            ) : (
              <div />
            )}

            <Link
              href={ROUTES.ENCICLOPEDIA}
              className="flex flex-col items-center justify-center gap-1 rounded-2xl border border-white/10 bg-white/5 p-4 text-center transition-colors hover:border-white/25 hover:bg-white/10"
            >
              <span className="text-accent-indigo-light flex items-center gap-1.5 font-mono text-[10px] font-bold uppercase">
                <i className="fa-solid fa-layer-group text-[10px]" aria-hidden="true" />
                <span>Índice da Enciclopédia</span>
              </span>
              <span className="text-xs text-white">Ver todas as {ENCYCLOPEDIA_CATALOG.length} obras</span>
            </Link>

            {next ? (
              <Link
                href={`${ROUTES.ENCICLOPEDIA}/${next.slug}`}
                className="flex flex-col items-end gap-1 rounded-2xl border border-white/10 bg-slate-950/60 p-4 text-right transition-colors hover:border-white/25 hover:bg-slate-900/70"
              >
                <span className="text-text-dim flex items-center gap-1.5 font-mono text-[10px] uppercase">
                  <span>Próximo</span>
                  <i className="fa-solid fa-arrow-right text-[9px]" aria-hidden="true" />
                </span>
                <span className="text-sm font-bold text-white">{next.shortTitle}</span>
              </Link>
            ) : (
              <div />
            )}
          </nav>
        </div>
      </div>
    </div>
  );
}
