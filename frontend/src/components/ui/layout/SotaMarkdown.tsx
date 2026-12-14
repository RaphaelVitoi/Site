'use client';

import dynamic from 'next/dynamic';
import type { ElementType, ReactNode, ReactElement } from 'react';
import { useEffect, useId, useMemo, useState } from 'react';
import ReactMarkdown, { type Components } from 'react-markdown';
import rehypeKatex from 'rehype-katex';
import rehypeSlug from 'rehype-slug';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';
import { isEmbeddableMediaUrl, isExternalHttpUrl } from '@/lib/markdown-url-policy';

// FE-09 (auditoria 2026-09-17): o mermaid era importado estaticamente e entrava no bundle das 28
// páginas que usam este componente. Medido no dev, um artigo sem nenhum diagrama carregava 1.144 KB do
// core do mermaid. Agora ele só é baixado quando um bloco ```mermaid é de fato renderizado.
type MermaidApi = typeof import('mermaid').default;
let mermaidPronto: Promise<MermaidApi> | null = null;

export function carregarMermaid(): Promise<MermaidApi> {
  mermaidPronto ??= import('mermaid').then(({ default: mermaid }) => {
    mermaid.initialize({
      startOnLoad: false,
      theme: 'dark',
      // SEGURANCA: 'strict' e nao 'loose'. O modo 'loose' habilita HTML arbitrario
      // dentro dos rotulos e diretivas `click` que executam JavaScript. O conteudo
      // deste componente nao e todo estatico: a rota /biblioteca/[slug] renderiza
      // `content.body` vindo do banco via loader server-side, com caminho de
      // ingestao no backend. Em 'strict' o mermaid sanitiza o SVG com DOMPurify,
      // o que torna seguro injetar a saida de `render` abaixo.
      securityLevel: 'strict',
      fontFamily: 'var(--font-heading)',
    });
    return mermaid;
  });
  return mermaidPronto;
}

// SOTA: Offloading do ReactPlayer para evitar travamento de hidratação (SSR) e reduzir FCP.
const ReactPlayer = dynamic(() => import('react-player'), { ssr: false });

interface SotaMarkdownProps {
  content: string;
  onRelativeLinkClick?: (href: string) => void;
  /** O3 Goldfish: todo `h1` do Markdown vira `h2` — use sob um header que já emite o H1 da página. */
  demoteHeadings?: boolean;
}

/**
 * O mermaid gera o SVG numa string e o React o insere. Antes o `mermaid.run` reescrevia os filhos de
 * um nó que o React gerenciava: marcava o nó como processado e nunca re-renderizava quando `code`
 * mudava, e a reconciliação podia colidir com o DOM alterado por fora.
 */
const MermaidChart = ({ code }: { code: string }) => {
  const id = `mermaid-${useId().replace(/[^a-zA-Z0-9_-]/g, '')}`;
  const [svg, setSvg] = useState<string | null>(null);
  const [falhou, setFalhou] = useState(false);

  useEffect(() => {
    let ativo = true;
    setSvg(null);
    setFalhou(false);
    carregarMermaid()
      .then((mermaid) => mermaid.render(id, code))
      .then(({ svg: gerado }) => {
        if (ativo) setSvg(gerado);
      })
      .catch((err: unknown) => {
        if (!ativo) return;
        console.error('Mermaid Render Error:', err);
        setFalhou(true);
      });
    return () => {
      ativo = false;
    };
  }, [code, id]);

  const classe =
    'sota-scroll-inner mermaid my-8 flex justify-center overflow-x-auto rounded-3xl border border-white/5 bg-black/40 p-6 shadow-inner [&_svg]:mx-auto [&_svg]:h-auto [&_svg]:max-w-full';
  if (svg) {
    // Saída de mermaid.render sob securityLevel 'strict' (sanitizada por DOMPurify).
    return <section tabIndex={0} aria-label="Diagrama" className={classe} dangerouslySetInnerHTML={{ __html: svg }} />; // NOSONAR: regiao rolavel focavel por teclado e o padrao axe (scrollable-region-focusable)
  }
  return (
    <div className="my-8 rounded-3xl border border-white/5 bg-black/40 p-6 shadow-inner">
      {falhou && (
        <div className="mb-3 inline-flex items-center space-x-1.5 rounded-full border border-amber-500/30 bg-amber-500/10 px-2.5 py-0.5 text-[10px] font-semibold text-amber-300">
          <i className="fa-solid fa-diagram-project"></i>
          <span>Diagrama exibido em modo código</span>
        </div>
      )}
      <section
        tabIndex={0} // NOSONAR: regiao rolavel focavel por teclado e o padrao axe (scrollable-region-focusable); remover quebraria o acesso por teclado
        aria-label="Diagrama em modo código"
        className="sota-scroll-inner text-text-muted overflow-x-auto font-mono text-xs whitespace-pre"
        aria-busy={!falhou}
      >
        {code}
      </section>
    </div>
  );
};

// SOTA: Componente para Títulos Interativos com Copiar Link.
// O heading em si não é clicável (não bloqueia seleção de texto); a cópia é
// um botão focável separado, visível no hover E no foco por teclado.
const HeadingWithCopy = ({ level, children, id }: { level: 2 | 3; children: ReactNode; id: string | undefined }) => {
  const Tag = `h${level}` as ElementType;
  const [copied, setCopied] = useState(false);

  const handleCopy = async () => {
    if (!id) return;
    const url = `${globalThis.location.origin}${globalThis.location.pathname}#${id}`;
    try {
      await navigator.clipboard.writeText(url);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Clipboard negado/indisponível: não afirma cópia que não aconteceu.
    }
  };

  // h2 = quebra de seção cerimonial centrada (padrão SectionHeader das aulas);
  // h3 = degrau interno à esquerda, em branco pleno.
  const baseStyles =
    level === 2
      ? 'text-text-bright mt-14 mb-6 text-center text-[clamp(2.2rem,5vw,3.5rem)] leading-[1.05] font-black tracking-tight'
      : 'text-text-bright mt-10 mb-4 text-xl font-bold tracking-tight';

  return (
    <Tag id={id} className={`${baseStyles} group relative flex scroll-mt-32 items-center gap-4`}>
      <span className={level === 2 ? 'grow text-center' : 'grow'}>{children}</span>
      {id &&
        (copied ? (
          <span
            className={`animate-fade-in ${level === 2 ? 'absolute right-0' : ''} rounded-full border border-emerald-400/20 bg-emerald-400/10 px-3 py-1 font-mono text-[0.6rem] font-black tracking-[0.2em] text-emerald-400 uppercase shadow-lg`}
          >
            Link Copiado
          </span>
        ) : (
          <button
            type="button"
            onClick={handleCopy}
            aria-label="Copiar link para esta seção"
            title="Copiar link para esta seção"
            className={`text-text-muted hover:text-accent-indigo focus-visible:ring-accent-indigo/60 ${level === 2 ? 'absolute right-0' : 'shrink-0'} cursor-pointer rounded-full border border-transparent p-1.5 opacity-0 transition-all group-hover:opacity-60 hover:border-white/15 hover:opacity-100 focus-visible:opacity-100 focus-visible:ring-2 focus-visible:outline-none`}
          >
            <i className="fa-solid fa-link text-[0.6em]" aria-hidden="true"></i>
          </button>
        ))}
    </Tag>
  );
};

const DIM_REGEX = /\|\s*(\d+)\s*[x:]\s*(\d+)/;

const markdownComponents: Components = {
  h1: ({ children, id }) => (
    <h1
      id={id}
      className="text-text-bright mt-16 mb-8 border-b border-white/10 pb-6 text-3xl font-black tracking-tighter uppercase drop-shadow-[0_0_15px_rgba(255,255,255,0.1)]"
    >
      {children}
    </h1>
  ),
  h2: ({ children, id }: { children?: ReactNode; id?: string | undefined }) => (
    // NOSONAR: id opcional exigido pelo tipo Components + exactOptionalPropertyTypes
    <HeadingWithCopy level={2} id={id}>
      {children}
    </HeadingWithCopy>
  ),
  h3: ({ children, id }: { children?: ReactNode; id?: string | undefined }) => (
    // NOSONAR: id opcional exigido pelo tipo Components + exactOptionalPropertyTypes
    <HeadingWithCopy level={3} id={id}>
      {children}
    </HeadingWithCopy>
  ),
  p: ({ children }) => (
    <p className="text-text-muted mb-8 text-[1.05rem] leading-loose font-medium opacity-90">{children}</p>
  ),
  ul: ({ children }) => <ul className="text-text-muted mb-10 list-disc space-y-4 pl-8 text-[1rem]">{children}</ul>,
  ol: ({ children, start }) => (
    <ol start={start} className="text-text-muted mb-10 list-decimal space-y-4 pl-8 text-[1rem]">
      {children}
    </ol>
  ),
  li: ({ children }) => <li className="pl-2">{children}</li>,
  strong: ({ children }) => <strong className="text-text-bright font-black drop-shadow-sm">{children}</strong>,
  blockquote: ({ children }) => (
    <blockquote className="border-accent-indigo/40 text-text-muted my-12 rounded-2xl border-l-4 bg-white/3 py-6 pl-8 text-xl italic shadow-inner backdrop-blur-sm">
      {children}
    </blockquote>
  ),
  a: ({ children, href, title }) => {
    if (isEmbeddableMediaUrl(href)) {
      return (
        <div className="group my-14 aspect-video overflow-hidden rounded-4xl border border-white/10 bg-black/40 shadow-[0_40px_80px_rgba(0,0,0,0.7)]">
          <ReactPlayer src={href} width="100%" height="100%" controls />
        </div>
      );
    }
    return (
      <a
        href={href}
        title={title}
        className="text-accent-indigo-light decoration-accent-indigo/40 hover:decoration-accent-indigo font-bold underline underline-offset-4 transition-all hover:text-white"
        target={isExternalHttpUrl(href) ? '_blank' : undefined}
        rel={isExternalHttpUrl(href) ? 'noopener noreferrer' : undefined}
      >
        {children}
      </a>
    );
  },
  code: ({ className, children }) => {
    const match = /language-(\w+)/.exec(className || '');
    const isInline = !className;

    // Função auxiliar segura para extração de texto sem Node in context
    const extractText = (node: ReactNode): string => {
      if (typeof node === 'string' || typeof node === 'number') return String(node);
      if (Array.isArray(node)) return node.map(extractText).join('');
      if (node && typeof node === 'object' && 'props' in node) {
        const element = node as ReactElement<{ children?: ReactNode }>;
        if (element.props?.children) {
          return extractText(element.props.children);
        }
      }
      return '';
    };

    const codeString = extractText(children);
    if (!isInline && match?.[1] === 'mermaid') {
      return <MermaidChart code={codeString.replace(/\n$/, '')} />;
    }
    return isInline ? (
      <code className="bg-accent-indigo/10 text-accent-indigo-light border-accent-indigo/20 rounded-lg border px-2 py-1 font-mono text-[0.9rem] shadow-sm">
        {children}
      </code>
    ) : (
      <code className="sota-scroll-inner text-text-bright shadow-3xl my-12 block overflow-x-auto rounded-3xl border border-white/5 bg-[#020617]/80 p-8 font-mono text-[0.9rem] leading-loose tabular-nums backdrop-blur-xl">
        {children}
      </code>
    );
  },
  hr: () => <hr className="my-8 border-t border-white/5 opacity-50" />,
  table: ({ children }) => (
    <section
      tabIndex={0} // NOSONAR: regiao rolavel focavel por teclado e o padrao axe (scrollable-region-focusable); remover quebraria o acesso por teclado
      aria-label="Tabela rolável"
      className="sota-scroll-inner focus-visible:ring-accent-indigo/60 relative my-10 w-full overflow-x-auto rounded-3xl border border-white/10 bg-black/40 shadow-2xl backdrop-blur-md focus-visible:ring-2 focus-visible:outline-none"
    >
      <table className="w-full border-collapse text-left text-[0.9rem]">{children}</table>
    </section>
  ),
  thead: ({ children }) => <thead className="border-b border-white/10 bg-white/5">{children}</thead>,
  th: ({ children, align }) => (
    <th align={align} className="text-text-muted p-4 text-xs font-black tracking-[0.15em] whitespace-nowrap uppercase">
      {children}
    </th>
  ),
  img: ({ src, alt, width, height }) => {
    let resolvedWidth = width;
    let resolvedHeight = height;
    let cleanAlt = alt || '';

    // SOTA: Blindagem de CLS com resolução de aspecto intrínseco por props ou sintaxe alt (ex: ![Fig|16:9](...) ou ![Fig | 16:9](...))
    const dimMatch = DIM_REGEX.exec(cleanAlt);
    if (dimMatch && (!resolvedWidth || !resolvedHeight)) {
      resolvedWidth = Number(dimMatch[1]);
      resolvedHeight = Number(dimMatch[2]);
      cleanAlt = cleanAlt.replace(DIM_REGEX, '').trim();
    }

    const aspectRatio = resolvedWidth && resolvedHeight ? `${resolvedWidth} / ${resolvedHeight}` : undefined;

    return (
      <img
        src={src}
        alt={cleanAlt}
        width={resolvedWidth}
        height={resolvedHeight}
        loading="lazy"
        decoding="async"
        style={aspectRatio ? { aspectRatio } : undefined}
        className="my-8 h-auto max-w-full rounded-3xl border border-white/10 bg-white/5 shadow-2xl"
      />
    );
  },
  td: ({ children, align }) => (
    <td
      align={align}
      className="text-text-main max-w-md min-w-28 border-b border-white/5 p-4 align-top text-sm wrap-break-word opacity-90"
    >
      {children}
    </td>
  ),
};

function isRelativeDocLink(href: string | undefined): href is string {
  if (!href) return false;
  if (href.startsWith('#')) return false;
  if (isExternalHttpUrl(href)) return false;
  return !/^[a-z][a-z0-9+.-]*:/.test(href.toLowerCase());
}

function createMarkdownComponents(onRelativeLinkClick?: (href: string) => void, demoteHeadings = false): Components {
  const withLinkHandler: Components = onRelativeLinkClick
    ? {
        ...markdownComponents,
        a: ({ children, href, title }) => {
          if (isEmbeddableMediaUrl(href)) {
            return (
              <div className="group my-14 aspect-video overflow-hidden rounded-4xl border border-white/10 bg-black/40 shadow-[0_40px_80px_rgba(0,0,0,0.7)]">
                <ReactPlayer src={href} width="100%" height="100%" controls />
              </div>
            );
          }
          if (isRelativeDocLink(href)) {
            return (
              <a
                href={href}
                title={title || `Abrir no explorador: ${href}`}
                onClick={(event) => {
                  event.preventDefault();
                  onRelativeLinkClick(href);
                }}
                className="text-accent-indigo-light decoration-accent-indigo/40 hover:decoration-accent-indigo cursor-pointer font-bold underline underline-offset-4 transition-all hover:text-white"
              >
                {children}
              </a>
            );
          }
          return (
            <a
              href={href}
              title={title}
              className="text-accent-indigo-light decoration-accent-indigo/40 hover:decoration-accent-indigo font-bold underline underline-offset-4 transition-all hover:text-white"
              target={isExternalHttpUrl(href) ? '_blank' : undefined}
              rel={isExternalHttpUrl(href) ? 'noopener noreferrer' : undefined}
            >
              {children}
            </a>
          );
        },
      }
    : markdownComponents;

  if (!demoteHeadings) return withLinkHandler;
  return {
    ...withLinkHandler,
    h1: ({ children, id }: { children?: ReactNode; id?: string | undefined }) => (
      // NOSONAR: id opcional exigido pelo tipo Components + exactOptionalPropertyTypes
      <HeadingWithCopy level={2} id={id}>
        {children}
      </HeadingWithCopy>
    ),
  };
}

export function SotaMarkdown({ content, onRelativeLinkClick, demoteHeadings }: Readonly<SotaMarkdownProps>) {
  useEffect(() => {
    // SOTA v8.0 GOLD: KaTeX CSS lazy-loaded via dynamic import para não inflar o bundle
    // de páginas que não renderizam matemática. A importação é idempotente e cacheada.
    void import('katex/dist/katex.min.css');
  }, []);

  const resolvedComponents = useMemo(
    () => createMarkdownComponents(onRelativeLinkClick, demoteHeadings),
    [onRelativeLinkClick, demoteHeadings],
  );

  if (!content) return null;

  const normalizedContent = content.replace(/<\/?(?:strong|b)>/gi, '**').replace(/<\/?(?:em|i)>/gi, '*');

  return (
    <div className="text-text-main sota-markdown-content animate-fade-in mx-auto w-full max-w-(--measure-wide) min-w-0 font-sans leading-relaxed">
      <ReactMarkdown
        remarkPlugins={[remarkGfm, remarkMath]}
        rehypePlugins={[rehypeSlug, [rehypeKatex, { strict: false }]]}
        components={resolvedComponents}
      >
        {normalizedContent}
      </ReactMarkdown>
    </div>
  );
}
