import { extractMarkdownToc } from '@/lib/heading-slugger';

export interface TocItem {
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
  let finalToc: TocItem[];
  if (toc) {
    finalToc = [...toc];
  } else if (content) {
    finalToc = extractMarkdownToc(content);
  } else {
    finalToc = [];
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
