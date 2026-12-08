import { extractMarkdownToc, normalizeEncyclopediaMarkdown } from '@/lib/encyclopedia';

describe('encyclopedia: normalização de markdown', () => {
  it('remove o H1 duplicado mesmo com linha em branco após o frontmatter', () => {
    const raw = ['---', 'title: Arco 01', '---', '', '# Arco 01 12', '', '## Seção Um', '', 'Corpo.'].join('\n');
    const normalized = normalizeEncyclopediaMarkdown(raw);
    expect(normalized.startsWith('## Seção Um')).toBe(true);
    expect(normalized).not.toContain('# Arco 01 12');
  });

  it('remove o H1 duplicado colado ao frontmatter', () => {
    const raw = ['---', 'title: X', '---', '# Título Duplicado', '## Seção'].join('\n');
    expect(normalizeEncyclopediaMarkdown(raw).startsWith('## Seção')).toBe(true);
  });

  it('TOC ignora headings em code fences', () => {
    const toc = extractMarkdownToc(['## Real', '', '```', '## Falso', '```', '', '## Real'].join('\n'));
    expect(toc.map((i) => i.slug)).toEqual(['real', 'real-1']);
  });
});
