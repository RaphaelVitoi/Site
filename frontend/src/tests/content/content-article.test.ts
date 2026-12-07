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
      { level: 2, text: 'Fundamentação & Equilíbrio', slug: 'fundamentação-equilíbrio' },
      { level: 3, text: '1.1 A Não-Ergodicidade', slug: '11-a-não-ergodicidade' },
      { level: 2, text: 'SEÇÃO II: Calibração Ótima!', slug: 'seção-ii-calibração-ótima' },
    ]);
  });

  it('retorna lista vazia sem headings', () => {
    expect(extractTableOfContents('só texto corrido')).toEqual([]);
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
