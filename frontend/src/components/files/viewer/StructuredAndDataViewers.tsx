'use client';

import { useEffect, useMemo, useState } from 'react';
import {
  createStableKeys,
  formatCellValue,
  formatFileSize,
  type ChartDataPoint,
  type DocxBlock,
  type FileContent,
  type FileItem,
  type PptxSlide,
  type StructuredDocument,
} from './types';

function DocxBlocksView({ blocks }: { readonly blocks: readonly DocxBlock[] }) {
  const blockKeys = createStableKeys(blocks, (block) => JSON.stringify(block));
  return (
    <article className="mx-auto w-full max-w-3xl space-y-1 pb-6">
      {blocks.map((block, i) => {
        const key = blockKeys[i];
        switch (block.type) {
          case 'title':
            return (
              <h1 key={key} className="pt-4 pb-3 text-2xl leading-tight font-black tracking-tight text-white">
                {block.text}
              </h1>
            );
          case 'heading': {
            const level = Math.min(Math.max(block.level ?? 1, 1), 4);
            const Heading = `h${level}` as 'h1' | 'h2' | 'h3' | 'h4';
            const cls = [
              'pt-5 pb-1.5 font-bold text-white',
              level === 1 && 'border-accent-indigo/40 border-l-2 pl-3 text-xl',
              level === 2 && 'border-white/15 border-l-2 pl-3 text-lg',
              level === 3 && 'pl-1 text-base',
              level === 4 && 'pl-1 text-sm text-indigo-200',
            ]
              .filter(Boolean)
              .join(' ');
            return (
              <Heading key={key} className={cls}>
                {block.text}
              </Heading>
            );
          }
          case 'item':
            return (
              <div key={key} className="flex items-start gap-2 py-0.5 pl-4 text-sm leading-6 text-neutral-200">
                <i className="fa-solid fa-caret-right text-accent-indigo-light mt-1 shrink-0 text-[10px]"></i>
                <span>{block.text}</span>
              </div>
            );
          case 'table': {
            const rows = block.rows ?? [];
            if (rows.length === 0) return null;
            const [head, ...body] = rows;
            if (!head) return null;
            const headKeys = createStableKeys(head, (cell) => cell);
            const bodyKeys = createStableKeys(body, (row) => JSON.stringify(row));
            return (
              <div key={key} className="my-3 overflow-x-auto rounded-lg border border-white/10">
                <table className="w-full border-collapse text-left text-xs">
                  <thead>
                    <tr className="bg-white/5">
                      {head.map((cell, ci) => (
                        <th key={headKeys[ci]} className="border-b border-white/10 px-3 py-2 font-semibold text-indigo-200">
                          {cell}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {body.map((row, ri) => {
                      const cellKeys = createStableKeys(row, (cell) => cell);
                      return (
                        <tr key={bodyKeys[ri]} className="odd:bg-white/2 hover:bg-white/5">
                          {row.map((cell, ci) => (
                            <td key={cellKeys[ci]} className="border-b border-white/5 px-3 py-1.5 text-neutral-300">
                              {cell}
                            </td>
                          ))}
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            );
          }
          default:
            return (
              <p key={key} className="py-1 text-sm leading-7 text-neutral-200">
                {block.text}
              </p>
            );
        }
      })}
    </article>
  );
}

function PptxDeckView({ slides }: { readonly slides: readonly PptxSlide[] }) {
  const [index, setIndex] = useState(0);
  const total = slides.length;
  const safeIndex = Math.min(index, Math.max(total - 1, 0));
  const slide = slides[safeIndex];
  const slideKeys = createStableKeys(slides, (item) => `${item.title}\u0000${item.bullets.join('\u0000')}`);
  const bulletKeys = slide ? createStableKeys(slide.bullets, (bullet) => bullet) : [];

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
        e.preventDefault();
        setIndex((i) => Math.min(i + 1, total - 1));
      } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
        e.preventDefault();
        setIndex((i) => Math.max(i - 1, 0));
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [total]);

  if (!slide) return null;

  return (
    <div className="flex min-h-0 grow flex-col items-center justify-center gap-3">
      <div className="w-full max-w-3xl">
        <div className="relative aspect-video w-full overflow-hidden rounded-xl border border-white/10 bg-linear-to-br from-[#101a33] via-[#0d1424] to-[#0a0f1e] shadow-2xl">
          <div className="absolute inset-x-0 top-0 h-1 bg-linear-to-r from-indigo-500/70 via-sky-400/50 to-transparent"></div>
          <div className="flex h-full flex-col justify-center gap-4 p-8 md:p-12">
            {slide.title && (
              <h2 className="text-xl leading-snug font-black tracking-tight text-white md:text-3xl">{slide.title}</h2>
            )}
            {slide.bullets.length > 0 && (
              <ul className="space-y-2.5">
                {slide.bullets.map((bullet, i) => (
                  <li key={bulletKeys[i]} className="flex items-start gap-3 text-sm leading-6 text-indigo-100/90 md:text-base">
                    <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-sky-400"></span>
                    <span>{bullet}</span>
                  </li>
                ))}
              </ul>
            )}
            {!slide.title && slide.bullets.length === 0 && (
              <p className="text-text-muted text-sm italic">Slide vazio.</p>
            )}
          </div>
          <span className="text-text-muted/50 absolute right-4 bottom-3 font-mono text-[10px]">
            {safeIndex + 1}/{total}
          </span>
        </div>
      </div>

      <div className="flex items-center gap-3">
        <button
          type="button"
          onClick={() => setIndex((i) => Math.max(i - 1, 0))}
          disabled={safeIndex === 0}
          aria-label="Slide anterior"
          className="text-text-muted flex h-8 w-8 items-center justify-center rounded-lg border border-white/10 bg-white/5 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-30"
        >
          <i className="fa-solid fa-chevron-left text-[11px]"></i>
        </button>
        <div className="flex items-center gap-1">
          {slides.map((_, i) => (
            <button
              key={slideKeys[i]}
              type="button"
              onClick={() => setIndex(i)}
              aria-label={`Ir para slide ${i + 1}`}
              className={`h-1.5 rounded-full transition-all ${
                i === safeIndex ? 'w-5 bg-indigo-400' : 'w-1.5 bg-white/20 hover:bg-white/40'
              }`}
            />
          ))}
        </div>
        <button
          type="button"
          onClick={() => setIndex((i) => Math.min(i + 1, total - 1))}
          disabled={safeIndex >= total - 1}
          aria-label="Próximo slide"
          className="text-text-muted flex h-8 w-8 items-center justify-center rounded-lg border border-white/10 bg-white/5 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-30"
        >
          <i className="fa-solid fa-chevron-right text-[11px]"></i>
        </button>
        <span className="text-text-muted ml-1 font-mono text-[10px]">
          {safeIndex + 1} / {total}
        </span>
      </div>
    </div>
  );
}

export function StructuredDocumentViewer({ structured }: { readonly structured: StructuredDocument }) {
  if (structured.kind === 'pptx') {
    const slides = structured.slides ?? [];
    if (slides.length === 0) {
      return <p className="text-text-muted p-4 text-xs italic">Apresentação sem slides detectados.</p>;
    }
    return <PptxDeckView slides={slides} />;
  }
  const blocks = structured.blocks ?? [];
  if (blocks.length === 0) {
    return <p className="text-text-muted p-4 text-xs italic">Documento sem conteúdo estruturado.</p>;
  }
  return (
    <div className="max-h-[68vh] grow overflow-y-auto pr-1">
      <DocxBlocksView blocks={blocks} />
    </div>
  );
}

interface SpreadsheetViewerProps {
  readonly headers: string[];
  readonly rows: unknown[][];
  readonly sheets?: string[];
  readonly activeSheet?: string | null;
  readonly onSelectSheet?: (sheet: string) => void;
  readonly gridSearch: string;
  readonly setGridSearch: (val: string) => void;
  readonly chartData: ChartDataPoint[] | null;
}

export function SpreadsheetViewer({
  headers,
  rows,
  sheets,
  activeSheet,
  onSelectSheet,
  gridSearch,
  setGridSearch,
  chartData,
}: Readonly<SpreadsheetViewerProps>) {
  const [selectedSeriesKey, setSelectedSeriesKey] = useState<string>('');
  const numericSeriesKeys = useMemo(() => {
    const firstPoint = chartData?.[0];
    if (!firstPoint) return [];
    return Object.keys(firstPoint).filter((k) => k !== 'name');
  }, [chartData]);

  const activeChartSeries = useMemo(() => {
    if (!chartData || numericSeriesKeys.length === 0) return null;
    const key =
      selectedSeriesKey && numericSeriesKeys.includes(selectedSeriesKey) ? selectedSeriesKey : numericSeriesKeys[0];
    if (!key) return null;
    const vals = chartData.map((p) => Number(p[key] || 0));
    const max = Math.max(...vals, 1);
    const min = Math.min(...vals, 0);
    return { key, min, max };
  }, [chartData, numericSeriesKeys, selectedSeriesKey]);

  const filteredRows = useMemo(() => {
    const q = gridSearch.trim().toLowerCase();
    if (!q) return rows;
    return rows.filter((row: unknown[]) => row.some((val) => formatCellValue(val).toLowerCase().includes(q)));
  }, [rows, gridSearch]);

  return (
    <div className="flex min-h-0 grow flex-col space-y-4">
      {sheets && sheets.length > 1 && onSelectSheet && (
        <div className="flex flex-wrap items-center gap-1.5 rounded-lg border border-white/5 bg-black/30 p-1.5">
          <span className="text-text-muted px-2 text-[10px] font-semibold uppercase">Abas:</span>
          {sheets.map((sheet) => {
            const isActive = sheet === activeSheet;
            return (
              <button
                key={sheet}
                type="button"
                onClick={() => onSelectSheet(sheet)}
                className={`rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                  isActive
                    ? 'bg-accent-emerald/20 border border-emerald-500/40 text-emerald-300'
                    : 'text-text-muted border border-transparent hover:bg-white/5 hover:text-white'
                }`}
              >
                {sheet}
              </button>
            );
          })}
        </div>
      )}

      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
        <div className="flex items-center space-x-2">
          <div className="rounded border border-emerald-500/20 bg-emerald-500/10 px-2.5 py-1 text-[10px] font-semibold text-emerald-400">
            Planilha tabular carregada
          </div>
          <span className="text-text-muted text-[11px]">
            {filteredRows.length === rows.length
              ? `${rows.length} linhas analisadas`
              : `${filteredRows.length} de ${rows.length} linhas`}
          </span>
        </div>
        <div className="relative w-full sm:w-64">
          <i className="fa-solid fa-magnifying-glass text-text-muted absolute top-2.5 left-2.5 text-[11px]"></i>
          <input
            type="text"
            placeholder="Filtrar dados da planilha..."
            value={gridSearch}
            onChange={(e) => setGridSearch(e.target.value)}
            className="focus:border-accent-emerald w-full rounded-lg border border-white/10 bg-black/40 py-1.5 pr-3 pl-8 text-xs text-white transition-colors focus:outline-none"
          />
        </div>
      </div>

      <div className="max-h-120 grow overflow-auto rounded-xl border border-white/5 bg-black/20">
        <table className="w-full border-collapse text-left text-xs">
          <thead>
            <tr className="sticky top-0 border-b border-white/10 bg-neutral-900/90 font-bold text-white backdrop-blur-md">
              {headers.map((h: string, idx: number) => (
                <th key={`col-${idx}-${h}`} className="p-3 whitespace-nowrap">
                  {h}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {filteredRows.map((row: unknown[], rIdx: number) => {
              const rowKey = `row-${rIdx}-${formatCellValue(row[0])}`;
              return (
                <tr key={rowKey} className="border-b border-white/5 transition-colors hover:bg-white/5">
                  {row.map((val: unknown, cIdx: number) => {
                    const colKey = `cell-${rIdx}-${cIdx}-${headers[cIdx] || cIdx}`;
                    return (
                      <td key={colKey} className="text-text-muted max-w-xs truncate p-3 tabular-nums">
                        {formatCellValue(val)}
                      </td>
                    );
                  })}
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {chartData && activeChartSeries && (
        <div className="rounded-xl border border-white/5 bg-white/2 p-4">
          <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
            <h4 className="flex items-center space-x-2 text-xs font-bold tracking-wide text-white uppercase">
              <i className="fa-solid fa-chart-column text-accent-emerald-light"></i>
              <span>Tendência Tabular Interativa ({activeChartSeries.key})</span>
              <span className="text-text-muted font-mono text-[10px] font-normal lowercase">
                min {activeChartSeries.min.toLocaleString()} • max {activeChartSeries.max.toLocaleString()}
              </span>
            </h4>
            {numericSeriesKeys.length > 1 && (
              <div className="flex flex-wrap items-center gap-1">
                {numericSeriesKeys.slice(0, 6).map((seriesKey) => (
                  <button
                    key={seriesKey}
                    type="button"
                    onClick={() => setSelectedSeriesKey(seriesKey)}
                    className={`rounded px-2 py-0.5 text-[10px] transition-colors ${
                      activeChartSeries.key === seriesKey
                        ? 'border border-emerald-500/40 bg-emerald-500/20 text-emerald-300'
                        : 'text-text-muted border border-white/10 bg-black/30 hover:text-white'
                    }`}
                  >
                    {seriesKey}
                  </button>
                ))}
              </div>
            )}
          </div>
          <div className="text-text-muted flex h-32 items-end justify-between border-b border-l border-white/10 px-2 pt-2 font-mono text-[9px]">
            {chartData.map((pt) => {
              const val = Number(pt[activeChartSeries.key] || 0);
              const { min, max } = activeChartSeries;
              const pct = max === min ? 50 : ((val - min) / (max - min)) * 100;

              return (
                <div key={`chart-pt-${pt.name}`} className="group relative flex h-full grow flex-col items-center justify-end">
                  <div
                    style={{ height: `${Math.max(6, Math.min(pct, 100))}%` }}
                    className="w-3 rounded-t bg-emerald-400/60 transition-all group-hover:bg-emerald-400"
                  ></div>
                  <div className="pointer-events-none absolute -top-8 z-50 rounded border border-white/10 bg-black px-1.5 py-0.5 text-[8px] whitespace-nowrap text-white opacity-0 transition-opacity group-hover:opacity-100">
                    {activeChartSeries.key}: {val}
                  </div>
                  <span className="mt-1 shrink-0 text-[8px]">{pt.name}</span>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}

const AUDIO_EXTS = ['.mp3', '.wav', '.ogg', '.flac', '.m4a'] as const;

export function MediaOrArchiveViewer({
  selectedFile,
  fileContent,
  rawUrl,
}: Readonly<{
  readonly selectedFile: FileItem;
  readonly fileContent: FileContent | null;
  readonly rawUrl: string;
}>) {
  const [imgLoadFailed, setImgLoadFailed] = useState(false);

  if (fileContent?.type === 'image' && fileContent.data) {
    const imgSrc = fileContent.data.base64
      ? `data:image/${fileContent.data.format?.toLowerCase() || 'png'};base64,${fileContent.data.base64}`
      : rawUrl;

    return (
      <div className="grid min-h-0 grow grid-cols-1 gap-6 md:grid-cols-12">
        <div className="flex max-h-120 items-center justify-center rounded-xl border border-white/5 bg-black/40 p-4 md:col-span-8">
          {!imgLoadFailed ? (
            <img
              src={imgSrc}
              alt={selectedFile.name}
              width={800}
              height={600}
              loading="lazy"
              decoding="async"
              onError={() => setImgLoadFailed(true)}
              className="max-h-110 max-w-full rounded border border-white/10 object-contain shadow-2xl"
            />
          ) : (
            <div className="text-text-muted p-8 text-center text-xs">
              <i className="fa-solid fa-eye-slash mb-2 text-2xl"></i>
              <p>Não foi possível pré-visualizar a imagem inline.</p>
              <a
                href={rawUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="bg-accent-indigo-surface mt-3 inline-block rounded-lg px-3 py-1.5 text-xs text-white"
              >
                Abrir Imagem Completa
              </a>
            </div>
          )}
        </div>
        <div className="space-y-4 md:col-span-4">
          <div className="rounded-xl border border-white/5 bg-white/5 p-4">
            <h4 className="mb-2 text-xs font-bold tracking-wide text-white uppercase">Dimensões</h4>
            <p className="text-base font-black text-white">{fileContent.data.size}</p>
            <p className="text-text-muted mt-0.5 text-[10px] uppercase">Formato: {fileContent.data.format}</p>
          </div>
          {fileContent.data.exif && Object.keys(fileContent.data.exif).length > 0 && (
            <div className="max-h-75 overflow-y-auto rounded-xl border border-white/5 bg-white/5 p-4">
              <h4 className="mb-2 text-xs font-bold tracking-wide text-white uppercase">Metadados EXIF</h4>
              <div className="space-y-1.5">
                {Object.entries(fileContent.data.exif).map(([k, v]) => (
                  <div key={k} className="flex flex-col border-b border-white/5 pb-1">
                    <span className="text-text-muted text-[9px] uppercase">{k}</span>
                    <span className="font-mono text-xs break-all text-white">{v}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    );
  }

  if (selectedFile.category === 'media') {
    const lowerName = selectedFile.name.toLowerCase();
    const isAudio = AUDIO_EXTS.some((ext) => lowerName.endsWith(ext));

    return (
      <div className="flex max-h-137.5 grow flex-col items-center space-y-4 overflow-y-auto rounded-xl border border-white/5 bg-black/40 p-4">
        {isAudio ? (
          <div className="flex w-full max-w-md flex-col items-center justify-center space-y-6 py-12">
            <div className="bg-accent-indigo/10 border-accent-indigo/30 relative flex h-24 w-24 animate-pulse items-center justify-center rounded-full border">
              <i className="fa-solid fa-music text-accent-indigo text-4xl"></i>
            </div>
            <audio controls src={rawUrl} className="w-full shadow-lg">
              <track kind="captions" />
            </audio>
            <div className="text-text-muted w-full text-center text-xs">
              <i className="fa-solid fa-circle-info text-accent-indigo mr-1"></i>
              {fileContent?.message || 'Streaming de áudio direto. Use os controles para reproduzir.'}
            </div>
          </div>
        ) : (
          <>
            <video controls src={rawUrl} className="max-h-96 w-full rounded-xl border border-white/10 shadow-2xl">
              <track kind="captions" />
            </video>
            <div className="text-text-muted w-full text-center text-xs">
              <i className="fa-solid fa-circle-info text-accent-indigo mr-1"></i>
              {fileContent?.message || 'Streaming de vídeo local direto.'}
            </div>
          </>
        )}
      </div>
    );
  }

  if (fileContent?.type === 'archive' && fileContent.files) {
    return (
      <div className="flex grow flex-col space-y-3">
        <div className="flex items-center space-x-2 self-start rounded-lg border border-amber-500/20 bg-amber-500/10 px-3 py-1.5 text-xs text-amber-300">
          <i className="fa-solid fa-file-zipper"></i>
          <span>Conteúdo do Arquivo Compactado ({fileContent.files.length} itens)</span>
        </div>
        <div className="max-h-120 grow overflow-auto rounded-xl border border-white/5 bg-black/20">
          <table className="w-full border-collapse text-left text-xs">
            <thead>
              <tr className="sticky top-0 border-b border-white/10 bg-neutral-900/90 font-bold text-white">
                <th className="p-3">Nome do Arquivo</th>
                <th className="p-3 text-right">Tamanho</th>
              </tr>
            </thead>
            <tbody>
              {fileContent.files.map((file) => (
                <tr
                  key={`archive-file-${file.name}-${file.size}`}
                  className="border-b border-white/5 transition-colors hover:bg-white/5"
                >
                  <td className="text-text-main p-3 font-mono">
                    <i
                      className={`fa-solid ${file.is_dir ? 'fa-folder text-accent-indigo-light' : 'fa-file-code text-text-muted'} mr-2`}
                    ></i>
                    {file.name}
                  </td>
                  <td className="text-text-muted p-3 text-right font-mono">
                    {file.is_dir ? '-' : formatFileSize(file.size)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    );
  }

  return null;
}
