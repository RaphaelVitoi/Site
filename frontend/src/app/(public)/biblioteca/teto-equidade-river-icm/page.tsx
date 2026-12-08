/**
 * IDENTITY: Teto Equidade River ICM (Artigo Interativo SOTA v8.0 GOLD)
 * PATH: src/app/(public)/biblioteca/teto-equidade-river-icm/page.tsx
 * ROLE: Artigo técnico expondo a barreira invisível de valuation na última street.
 * VERSION: v8.0 GOLD
 */

'use client';

import dynamic from 'next/dynamic';
import Link from 'next/link';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import ContentFooter from '@/components/ui/layout/ContentFooter';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { ROUTES } from '@/constants/routes';
import { SITE_CONFIG } from '@/constants/site';

const EquityCalculator = dynamic(() => import('@/components/simulator/panels/EquityCalculator'), { ssr: false });

const content = `
# O Teto de Equidade no River

A última street do Hold'em (o River) sob a lente do ICM abriga um dos fenômenos mais letais para os agressores descalibrados: o **Teto de Equidade** (Equity Ceiling).

---

## 1. A Fronteira do Valuation

No Cash Game (ChipEV), se você aposta todas as suas fichas e é pago, o vencedor leva 100% do pote. O teto de ganho é simétrico ao risco.

No ICM, existe um teto de vidro termodinâmico. Como o primeiro colocado de um torneio nunca leva 100% da *prize pool*, existe um limite matemático para o seu *Valuation*. Mesmo que você acumule 99% das fichas do torneio, a sua equidade real (ICMev) nunca atingirá o prêmio total enquanto houver outros sobreviventes.

---

## 2. A Assimetria do River Jam

Quando você anuncia um *All-in* no River e toma call, não há mais cartas para bater. A variância randômica acaba. O que resta é a colisão pura de ranges.

Nesse ponto crítico, o **Risk Premium** cobra o seu pedágio máximo. Se você perde o All-in, seu valuation desaba para zero (Eliminação). Mas se você ganha, o seu valuation esbarra no **Teto de Equidade**. Essa assimetria exige que o agressor tenha uma proporção de *Value/Bluff* absurdamente restrita e que o defensor opere em um estado de *Overfold* estrutural.

---

## 3. O Laboratório do Teto ICM

Explore o orquestrador Malmuth-Harville abaixo. Atribua 90% das fichas do torneio a um único jogador e observe a coluna **ICM Eq %**. Note que, independentemente do quão gigantesco seja o seu *stack*, a mecânica de ICM impõe um limite de refração incontornável ao seu patrimônio real.
`;

export default function TetoEquidadeRiverPage() {
  return (
    <div className="bg-bg-base text-text-bright min-h-screen pb-24">
      <ContentPageHeader
        title="Teto de Equidade River"
        subtitle="A barreira invisível de Valuation e a assimetria brutal de risco na última street."
        category="Mecânica & ICM" categoryHref="/biblioteca?categoria=mecanica"
        icon="fa-arrow-up-right-dots"
      />

      <div className="sota-container py-12 md:py-24">
        <div className="mx-auto flex max-w-5xl flex-col gap-16">
          <GlassPanel className="border-l-accent-sky group hover:border-l-accent-indigo border-l-4 p-8 shadow-2xl transition-colors lg:p-12">
            <SotaMarkdown content={content} demoteHeadings />
          </GlassPanel>

          <GlassPanel className="border-accent-indigo/30 flex flex-col items-start justify-between gap-4 p-6 sm:flex-row sm:items-center">
            <div>
              <span className="text-accent-indigo-light block font-mono text-[10px] font-bold uppercase">
                Tratado Canônico (SSOT)
              </span>
              <h2 className="m-0 mt-1 text-base font-black tracking-tight text-white uppercase">
                Aprofundar na Prova Matemática Completa do River
              </h2>
              <p className="text-text-muted m-0 mt-1 text-sm">
                Leia a dedução algébrica integral da equação de indiferença, teste nos 45% e paradoxo do overbet.
              </p>
            </div>
            <Link
              href={`${ROUTES.ENCICLOPEDIA}/prova-matematica-teto-river`}
              className="border-accent-indigo/40 bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex shrink-0 items-center gap-2 rounded-full border px-5 py-2.5 text-xs font-black tracking-widest text-white uppercase transition-colors"
            >
              <i className="fa-solid fa-scroll text-xs" aria-hidden="true" />
              <span>Ler Prova Completa</span>
            </Link>
          </GlassPanel>

          <div className="relative z-10 w-full">
            <EquityCalculator />
          </div>
        </div>
      </div>

      <ContentFooter
        shareTitle={`Teto de Equidade River | ${SITE_CONFIG.author}`}
        shareUrl={`${SITE_CONFIG.baseUrl}${ROUTES.LIBRARY.TETO_EQUIDADE}`}
        backLinkHref={ROUTES.BIBLIOTECA}
        backLinkText="Voltar para Biblioteca"
      />
    </div>
  );
}
