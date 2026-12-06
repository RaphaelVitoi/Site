import { createHeadingSlugger } from '@/lib/heading-slugger';

interface TocItem {
  level: number;
  text: string;
  slug: string;
}

interface TableOfContentsProps {
  toc?: TocItem[];
  content?: string;
}

function getLevelMarginClass(level: number): string {
  switch (level) {
    case 3:
      return 'ml-6';
    case 4:
      return 'ml-12';
    default:
      return '';
  }
}

export default function TableOfContents({ toc, content }: Readonly<TableOfContentsProps>) {
  const finalToc: TocItem[] = toc ? [...toc] : [];

  if (finalToc.length === 0 && content) {
    const tocRegex = /^(#{2,3})\s+([^\r\n]+)/gm;
    const nextSlug = createHeadingSlugger();
    let tocMatch = tocRegex.exec(content);
    while (tocMatch !== null) {
      const level = tocMatch.at(1)?.length ?? 2;
      const matchedText = tocMatch.at(2) ?? '';
      const text = matchedText
        .replace(/\[([^[\]]*)\]\([^()]*\)/g, '$1')
        .replace(/[`*_~]/g, '')
        .trim();
      const slug = nextSlug(text);
      finalToc.push({ level, text, slug });
      tocMatch = tocRegex.exec(content);
    }
  }

  if (finalToc.length === 0) return null;

  return (
    <nav
      aria-label="Índice do conteúdo"
      className="mb-10 rounded-lg border border-white/5 bg-slate-900/40 p-6 shadow-inner"
    >
      <h2 className="text-accent-emerald-light mb-4 flex items-center font-mono text-xs tracking-widest uppercase">
        <i className="fa-solid fa-list-ul mr-3" /> Índice de Navegação
      </h2>
      <ul className="space-y-2">
        {finalToc.map((item) => (
          <li key={item.slug} className={getLevelMarginClass(item.level)}>
            <a
              href={`#${item.slug}`}
              className="text-text-muted hover:text-accent-emerald-light -ml-3 block border-l-2 border-transparent pl-3 text-sm transition-colors hover:border-emerald-400"
            >
              {item.text}
            </a>
          </li>
        ))}
      </ul>
    </nav>
  );
}
