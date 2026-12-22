'use client';

/**
 * IDENTITY: Index da Biblioteca SOTA (O Arquivo Akashico v7.0 GOLD)
 * PATH: src/app/biblioteca/page.tsx
 * ROLE: Organizar e exibir todos os artigos teóricos, mecânicos e laboratórios interativos documentados.
 * DESIGN: Diagramação simétrica áurea, busca em tempo real com fricção zero e categorização dinâmica.
 */

import { useState, useMemo, useEffect } from 'react';
import Link from 'next/link';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { ROUTES } from '@/constants/routes';
import { LIBRARY_CATEGORIES, type LibraryCategory } from '@/lib/editorial-catalog';

/** Busca em pt-BR sem fricção: ignora acentos e maiúsculas dos dois lados. */
function normalizeForSearch(value: string): string {
  return value
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase();
}

export default function BibliotecaIndexPage() {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string>('all');

  // Breadcrumb dos artigos aponta para cá com ?categoria=<id> (filtro compartilhável).
  useEffect(() => {
    const categoria = new URLSearchParams(window.location.search).get('categoria');
    if (categoria && LIBRARY_CATEGORIES.some((c) => c.id === categoria)) {
      setSelectedCategory(categoria);
    }
  }, []);

  const manualArticlesCount = LIBRARY_CATEGORIES.filter((c) => c.id !== 'enciclopedia' && c.id !== 'tratados').reduce(
    (acc, cat) => acc + cat.articles.length,
    0,
  );
  const volumesCount = LIBRARY_CATEGORIES.find((c) => c.id === 'enciclopedia')?.articles.length ?? 0;
  const treatisesCount = LIBRARY_CATEGORIES.find((c) => c.id === 'tratados')?.articles.length ?? 0;

  const totalArticles = useMemo(() => {
    return LIBRARY_CATEGORIES.reduce((acc, cat) => acc + cat.articles.length, 0);
  }, []);

  const totalLabs = useMemo(() => {
    return LIBRARY_CATEGORIES.reduce((acc, cat) => acc + cat.articles.filter((a) => a.isLab).length, 0);
  }, []);

  const filteredCategories = useMemo(() => {
    const query = normalizeForSearch(searchQuery.trim());
    return LIBRARY_CATEGORIES.map((category) => {
      if (selectedCategory !== 'all' && category.id !== selectedCategory) {
        return null;
      }
      const matchedArticles = category.articles.filter((art) => {
        if (!query) return true;
        const haystack = normalizeForSearch(
          [art.title, art.desc ?? '', art.slug, category.title, ...(art.searchTerms ?? [])].join(' '),
        );
        return haystack.includes(query);
      });
      if (matchedArticles.length === 0) return null;
      return { ...category, articles: matchedArticles };
    }).filter(Boolean) as LibraryCategory[];
  }, [searchQuery, selectedCategory]);

  const filteredCount = useMemo(
    () => filteredCategories.reduce((acc, cat) => acc + cat.articles.length, 0),
    [filteredCategories],
  );

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen pb-24">
      <ContentPageHeader
        title="A Mente Coletiva"
        subtitle="O arquivo doutrinário de Raphael Vitoi — ensaios teóricos, laboratórios de simulação e manifestos arquiteturais da Perspectiva Matemática (PMev), do primeiro axioma ao instrumento interativo."
        category="Biblioteca SOTA"
        icon="fa-book-open"
      />

      <div className="sota-container space-y-16 py-12 md:py-20">
        {/* Trilha de Aprendizado Recomendada */}
        <section className="from-accent-indigo/15 via-accent-violet/10 group relative overflow-hidden rounded-4xl border border-white/10 bg-linear-to-r to-transparent p-8 shadow-2xl backdrop-blur-2xl sm:p-12">
          <div className="bg-accent-indigo/10 group-hover:bg-accent-indigo/20 pointer-events-none absolute top-0 right-0 -mt-48 -mr-48 h-96 w-96 rounded-full blur-[120px] transition-colors duration-1000" />
          <div className="relative z-10 flex flex-col justify-between gap-8 lg:flex-row lg:items-center">
            <div className="max-w-2xl space-y-4">
              <div className="flex items-center gap-3">
                <span className="rounded-full bg-[#3730A3] px-3.5 py-1 text-[0.6rem] font-black tracking-[0.25em] text-white uppercase shadow-md">
                  Trilha SOTA
                </span>
                <span className="text-accent-indigo-light font-mono text-[0.65rem] font-bold tracking-widest uppercase">
                  {manualArticlesCount} Ensaios · {totalLabs} Laboratórios
                </span>
              </div>
              <h2 className="text-glow-indigo m-0 text-3xl font-black tracking-tighter text-white uppercase sm:text-4xl">
                Trilha de Estudo Recomendada
              </h2>
              <p className="text-text-muted m-0 text-sm leading-relaxed font-normal sm:text-base">
                Uma sequência de leitura desenhada para reconstruir, passo a passo, a percepção de risco, ICM e
                equidade: primeiro o conceito, depois o cálculo — e, por fim, o laboratório onde ambos se verificam.
              </p>
            </div>
            <div className="flex flex-wrap gap-3">
              <PathBadge step="1" label="Manifesto" href="/biblioteca/manifesto-sota-axiomas" />
              <PathBadge
                step="2"
                label="ICM &amp; Heurísticas"
                href="/biblioteca/entendendo-o-icm-e-suas-heuristicas"
              />
              <PathBadge step="3" label="Geometria do Risco" href="/biblioteca/geometria-do-risco" />
              <PathBadge step="4" label="Masterclass de ICM" href="/aulas/icm-masterclass" />
              <PathBadge step="5" label="Enciclopédia" href={ROUTES.ENCICLOPEDIA} />
            </div>
          </div>

          <div className="relative z-10 mt-6 flex flex-col items-start justify-between gap-4 border-t border-white/10 pt-5 sm:flex-row sm:items-center">
            <p className="text-text-muted m-0 text-xs sm:text-sm">
              <strong className="text-white">Atlas Científico (SSOT):</strong> consulta direta aos {volumesCount}{' '}
              volumes da Enciclopédia PMev — PKO, Mystery Bounty, Satélites e Rebuy — e aos {treatisesCount} tratados e
              provas formais do acervo.
            </p>
            <Link
              href={ROUTES.ENCICLOPEDIA}
              className="border-accent-indigo/40 bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex shrink-0 items-center gap-2 min-h-11 rounded-full border px-4 py-2 text-[0.65rem] font-black tracking-widest text-white uppercase transition-colors"
            >
              <i className="fa-solid fa-book-journal-whills text-xs" aria-hidden="true" />
              <span>Abrir Atlas da Enciclopédia</span>
            </Link>
          </div>
        </section>

        {/* Barra de Filtros e Busca Inteligente */}
        <section className="space-y-6">
          <div className="flex flex-col items-center justify-between gap-6 md:flex-row">
            {/* Categorias (Abas) */}
            <div className="flex w-full flex-wrap items-center gap-2 md:w-auto">
              <CategoryTab
                label="Todos"
                count={totalArticles}
                active={selectedCategory === 'all'}
                onClick={() => setSelectedCategory('all')}
              />
              {LIBRARY_CATEGORIES.map((cat) => (
                <CategoryTab
                  key={cat.id}
                  label={cat.title}
                  count={cat.articles.length}
                  active={selectedCategory === cat.id}
                  onClick={() => setSelectedCategory(cat.id)}
                />
              ))}
            </div>

            {/* Campo de Busca */}
            <div className="relative w-full md:w-80">
              <label htmlFor="biblioteca-search" className="sr-only">
                Buscar por conceito ou artigo
              </label>
              <i
                className="fa-solid fa-magnifying-glass text-text-dim pointer-events-none absolute top-1/2 left-4 -translate-y-1/2 text-xs"
                aria-hidden="true"
              />
              <input
                id="biblioteca-search"
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Buscar por conceito ou artigo..."
                className="placeholder:text-text-dim focus:border-accent-indigo focus:ring-accent-indigo/40 font-body w-full rounded-2xl border border-white/10 bg-slate-950/60 py-3 pr-14 pl-11 text-base text-white transition-all focus:ring-1 focus:outline-none sm:text-xs"
              />
              {searchQuery && (
                <button
                  type="button"
                  onClick={() => setSearchQuery('')}
                  aria-label="Limpar busca"
                  title="Limpar busca"
                  className="text-text-dim absolute top-1/2 right-1.5 flex min-h-11 min-w-11 -translate-y-1/2 items-center justify-center rounded-lg text-xs transition-colors hover:text-white"
                >
                  <i className="fa-solid fa-xmark" aria-hidden="true" />
                </button>
              )}
            </div>
            <p aria-live="polite" className="sr-only">
              {filteredCount} {filteredCount === 1 ? 'resultado' : 'resultados'}
            </p>
          </div>
        </section>

        {/* Grid Simétrico das Categorias e Artigos */}
        {filteredCategories.length === 0 ? (
          <div className="rounded-4xl border border-white/5 bg-black/20 py-20 text-center">
            <i className="fa-solid fa-book-skull text-text-dim mb-4 block text-4xl" />
            <p className="text-text-muted m-0 text-sm font-bold tracking-widest uppercase">
              {searchQuery ? `Nenhum artefato encontrado para "${searchQuery}".` : 'Nenhum artefato nesta seleção.'}
            </p>
            <button
              type="button"
              onClick={() => {
                setSearchQuery('');
                setSelectedCategory('all');
              }}
              className="text-accent-indigo-light mt-5 rounded-2xl border border-white/10 bg-white/5 px-5 py-2.5 min-h-11 text-xs font-black tracking-widest uppercase transition-colors hover:text-white"
            >
              Limpar busca e filtro
            </button>
          </div>
        ) : (
          <>
            {filteredCategories.some((c) => c.id === 'enciclopedia' || c.id === 'tratados') && (
              <Link
                href={ROUTES.ENCICLOPEDIA}
                className="group mb-8 flex flex-col items-start justify-between gap-4 rounded-4xl border border-violet-400/25 bg-slate-900/40 p-6 transition-colors duration-300 hover:border-violet-400/50 hover:bg-slate-900/60 sm:flex-row sm:items-center sm:p-8"
              >
                <div className="flex items-center gap-4">
                  <div className="text-accent-violet flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl border border-violet-400/30 bg-violet-400/10 text-xl">
                    <i className="fa-solid fa-book-journal-whills" aria-hidden="true" />
                  </div>
                  <div>
                    <h2 className="text-text-main m-0 text-base font-black tracking-wider uppercase transition-colors group-hover:text-white">
                      Enciclopédia PMev
                    </h2>
                    <p className="text-text-dim m-0 mt-1 text-sm leading-relaxed">
                      {volumesCount} volumes progressivos, {treatisesCount} tratados e provas formais e contratos
                      reproduzíveis, com ponte direta para os laboratórios.
                    </p>
                  </div>
                </div>
                <span className="text-accent-violet-light inline-flex shrink-0 items-center gap-2 text-xs font-black tracking-widest uppercase">
                  <span>Abrir o Atlas</span>
                  <i
                    className="fa-solid fa-arrow-right text-[10px] transition-transform group-hover:translate-x-1"
                    aria-hidden="true"
                  />
                </span>
              </Link>
            )}
            <div className="grid grid-cols-1 gap-8 md:grid-cols-2 xl:grid-cols-3">
              {filteredCategories
                .filter((c) => c.id !== 'enciclopedia' && c.id !== 'tratados')
                .map((category) => (
                  <GlassPanel
                    key={category.id}
                    className={`flex flex-col justify-between rounded-4xl border-t-4 bg-slate-900/40 p-6 transition-all duration-500 hover:bg-slate-900/60 sm:p-8 ${category.colorClass}`}
                  >
                    <div className="space-y-6">
                      <div className="flex items-center justify-between border-b border-white/5 pb-4">
                        <div className="flex items-center gap-3">
                          <div
                            className={`flex h-10 w-10 items-center justify-center rounded-xl border bg-white/5 ${category.colorClass}`}
                          >
                            <i className={`fa-solid ${category.icon} text-base`} />
                          </div>
                          <div>
                            <h2 className="m-0 text-base font-black tracking-wider text-white uppercase">
                              {category.title}
                            </h2>
                            <span className="text-text-dim font-mono text-[0.6rem] tracking-widest uppercase">
                              {category.articles.length} {category.articles.length === 1 ? 'ensaio' : 'ensaios'}
                            </span>
                          </div>
                        </div>
                        <span
                          className={`rounded-full border px-2.5 py-0.5 text-[0.55rem] font-black tracking-widest uppercase ${category.badgeClass}`}
                        >
                          SOTA
                        </span>
                      </div>

                      <div className="flex flex-col gap-2.5">
                        {category.articles.map((article) => (
                          <div
                            key={article.slug}
                            className="group/art flex flex-col gap-1 rounded-2xl border border-transparent p-3.5 transition-all hover:border-white/10 hover:bg-white/5"
                          >
                            <Link
                              href={article.href ?? `/biblioteca/${article.slug}`}
                              className="flex flex-col gap-1"
                            >
                              <div className="flex items-center justify-between gap-2">
                                <div className="flex items-center gap-2.5">
                                  <div className="bg-text-darker group-hover/art:bg-accent-indigo-surface h-1.5 w-1.5 rounded-full transition-colors" />
                                  <span className="text-text-main text-xs font-bold tracking-tight transition-colors group-hover/art:text-white">
                                    {article.title}
                                  </span>
                                </div>
                                {article.isLab && (
                                  <span className="bg-accent-indigo/20 text-accent-indigo-light border-accent-indigo/30 shrink-0 rounded border px-2 py-0.5 text-[0.5rem] font-black tracking-widest uppercase">
                                    LAB
                                  </span>
                                )}
                              </div>
                              {article.desc && (
                                <p
                                  title={article.desc}
                                  className="text-text-dim group-hover/art:text-text-muted m-0 line-clamp-2 pl-4 text-[0.7rem] font-normal transition-colors"
                                >
                                  {article.desc}
                                </p>
                              )}
                            </Link>
                            {article.relatedLabHref && (
                              <Link
                                href={article.relatedLabHref}
                                title={article.relatedLabLabel}
                                className="mt-1 ml-4 inline-flex w-fit min-h-8 items-center gap-1.5 rounded-full border border-emerald-400/30 bg-emerald-400/10 px-2.5 py-1 text-[0.55rem] font-black tracking-widest text-emerald-200 uppercase transition-colors hover:bg-emerald-400/20 hover:text-white"
                              >
                                <i className="fa-solid fa-flask-vial text-[0.5rem]" aria-hidden="true" />
                                <span>Testar no Simulador</span>
                                {article.relatedLabLabel && <span className="sr-only"> — {article.relatedLabLabel}</span>}
                              </Link>
                            )}
                          </div>
                        ))}
                      </div>
                    </div>
                  </GlassPanel>
                ))}
            </div>
          </>
        )}
      </div>
    </div>
  );
}

function CategoryTab({
  label,
  count,
  active,
  onClick,
}: Readonly<{
  label: string;
  count: number;
  active: boolean;
  onClick: () => void;
}>) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-pressed={active}
      className={`flex items-center gap-2 min-h-11 rounded-2xl border px-4 py-2 text-xs font-bold tracking-wider uppercase transition-all ${
        active
          ? 'border-[#4F46E5] bg-[#3730A3] text-white shadow-[0_0_15px_rgba(99,102,241,0.3)]'
          : 'text-text-muted border-white/5 bg-white/5 hover:border-white/10 hover:text-white'
      }`}
    >
      <span>{label}</span>
      <span
        className={`py-0.2 rounded-full px-1.5 text-[0.6rem] ${
          active ? 'bg-white/20 text-white' : 'text-text-dim bg-black/40'
        }`}
      >
        {count}
      </span>
    </button>
  );
}

function PathBadge({ step, label, href }: Readonly<{ step: string; label: string; href: string }>) {
  return (
    <Link
      href={href}
      className="bg-bg-panel/40 hover:border-accent-indigo/40 hover:bg-bg-panel/60 group/badge flex items-center gap-3 rounded-2xl border border-white/5 px-4 py-3 transition-all"
    >
      <span className="bg-accent-indigo-surface/10 text-accent-indigo-light border-accent-indigo/20 flex h-6 w-6 items-center justify-center rounded-lg border text-[0.65rem] font-black transition-colors group-hover/badge:bg-[#3730A3] group-hover/badge:text-white">
        {step}
      </span>
      <span className="text-text-dim text-[0.7rem] font-black tracking-widest uppercase transition-colors group-hover/badge:text-white">
        {label}
      </span>
      <i className="fa-solid fa-chevron-right text-text-darker text-[0.6rem] transition-transform group-hover/badge:translate-x-0.5" />
    </Link>
  );
}
