/**
 * Gera slugs compatíveis com `rehype-slug` / `github-slugger` preservando
 * acentuação Unicode (ex.: português `ç`, `ã`, `é`) e deduplicando títulos repetidos.
 */
export function createHeadingSlugger() {
  const occurrences: Record<string, number> = Object.create(null);

  return (value: string): string => {
    const base = value
      .toLowerCase()
      .replaceAll(/[^\p{L}\p{N}_ -]/gu, '')
      .replaceAll(' ', '-');

    let result = base;
    while (Object.hasOwn(occurrences, result)) {
      occurrences[base] = (occurrences[base] ?? 0) + 1;
      result = `${base}-${occurrences[base]}`;
    }
    occurrences[result] = 0;
    return result;
  };
}

/**
 * Aproxima o texto renderizado de um heading para o TOC enumerar o mesmo
 * slug do `rehype-slug`: spans matemáticos ($...$) são preservados verbatim
 * (a anotação MathML do KaTeX contém o TeX-fonte, com underscores), e fora
 * deles `*`, `` ` `` e `~` são formatação removível, enquanto underscores só
 * são removidos nas bordas das palavras (delimitadores de ênfase) —
 * underscores intrapalavra são texto literal no markdown renderizado.
 */
function stripHeadingFormatting(value: string): string {
  const segments = value.split(/(\$\$[\s\S]*?\$\$|\$[^$\n]+?\$)/g);
  return segments
    .map((segment, index) => {
      if (index % 2 === 1) return segment;
      return segment
        .replace(/[`*~]/g, '')
        .replace(/(?<![\p{L}\p{N}])_|_(?![\p{L}\p{N}])/gu, '');
    })
    .join('');
}

export interface MarkdownTocItem {
  readonly level: number;
  readonly text: string;
  readonly slug: string;
}

/**
 * Único extrator de TOC dos três pipelines (Biblioteca dinâmica, aulas,
 * enciclopédia). Varre linha a linha ignorando headings dentro de code
 * fences — o regex multiline anterior casava `##` dentro de blocos de
 * código e consumia o contador de dedup dos slugs seguintes.
 */
export function extractMarkdownToc(markdown: string): MarkdownTocItem[] {
  const toc: MarkdownTocItem[] = [];
  const nextSlug = createHeadingSlugger();
  let inFence = false;

  for (const line of markdown.split('\n')) {
    if (/^\s*(```|~~~)/.test(line)) {
      inFence = !inFence;
      continue;
    }
    if (inFence) continue;

    const match = /^(#{2,3})[ \t]+(\S[^\r\n]*)$/.exec(line);
    if (!match?.[1] || !match[2]) continue;

    const text = stripHeadingFormatting(match[2].replace(/\[([^[\]]*)\]\([^()]*\)/g, '$1')).trim();
    if (text) toc.push({ level: match[1].length, text, slug: nextSlug(text) });
  }

  return toc;
}
