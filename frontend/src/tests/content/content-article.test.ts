import { extractTableOfContents, SECTION_CATEGORIES } from '@/lib/content-article';

describe('content-article (O4): extração de TOC', () => {
  it('extrai H2/H3 com slug compatível com rehype-slug (github-slugger)', () => {
    const body = [
      '# Título principal não entra',
      '',
      '## Fundamentação & Equilíbrio',
      '',
      '### 1.1 A Não-Ergodicidade',
      '',
      '#### H4 não entra',
      '',
      '## SEÇÃO II: Calibração Ótima!',
    ].join('\n');

    expect(extractTableOfContents(body)).toEqual([
      // github-slugger remove o '&' deixando dois espaços -> dois hífens.
      { level: 2, text: 'Fundamentação & Equilíbrio', slug: 'fundamentação--equilíbrio' },
      { level: 3, text: '1.1 A Não-Ergodicidade', slug: '11-a-não-ergodicidade' },
      { level: 2, text: 'SEÇÃO II: Calibração Ótima!', slug: 'seção-ii-calibração-ótima' },
    ]);
  });

  it('retorna lista vazia sem headings', () => {
    expect(extractTableOfContents('só texto corrido')).toEqual([]);
  });

  it('deduplica headings repetidos como o rehype-slug', () => {
    const body = ['## Calibração', '', '## Calibração', '', '## Calibração'].join('\n');
    expect(extractTableOfContents(body).map((i) => i.slug)).toEqual(['calibração', 'calibração-1', 'calibração-2']);
  });

  it('ignora headings dentro de code fences', () => {
    const body = ['## Real', '', '```md', '## Exemplo em código', '```', '', '## Outro'].join('\n');
    expect(extractTableOfContents(body).map((i) => i.text)).toEqual(['Real', 'Outro']);
  });
});

describe('content-article (O4): namespace por seção', () => {
  it('aulas lê somente a categoria aulas', () => {
    expect(SECTION_CATEGORIES.aulas).toEqual(['aulas']);
  });

  it('biblioteca lê biblioteca + artigos (categorias medidas no banco)', () => {
    expect(SECTION_CATEGORIES.biblioteca).toEqual(['biblioteca', 'artigos']);
    expect(SECTION_CATEGORIES.biblioteca).not.toContain('aulas');
  });
});
