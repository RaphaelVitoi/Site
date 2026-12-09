jest.mock('@/lib/prisma', () => ({
  __esModule: true,
  default: { content: { findFirst: jest.fn() }, lesson: { findFirst: jest.fn() } },
}));

import prisma from '@/lib/prisma';
import { extractTableOfContents, getPublishedContent, SECTION_CATEGORIES } from '@/lib/content-article';

const contentFindFirst = prisma.content.findFirst as jest.Mock;
const lessonFindFirst = prisma.lesson.findFirst as jest.Mock;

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

describe('getPublishedContent — fallback Lesson (aulas)', () => {
  beforeEach(() => {
    contentFindFirst.mockReset();
    lessonFindFirst.mockReset();
  });

  it('Content publicado vence e Lesson nem é consultada', async () => {
    const row = {
      slug: 'a',
      title: 'A',
      category: 'aulas',
      description: null,
      body: 'corpo',
      createdAt: new Date(),
      updatedAt: new Date(),
    };
    contentFindFirst.mockResolvedValue(row);
    await expect(getPublishedContent('aulas', 'a')).resolves.toEqual(row);
    expect(lessonFindFirst).not.toHaveBeenCalled();
  });

  it('sem Content, Lesson de aulas alimenta o mesmo contrato', async () => {
    contentFindFirst.mockResolvedValue(null);
    const createdAt = new Date('2026-01-01T00:00:00Z');
    lessonFindFirst.mockResolvedValue({
      slug: 'aula-1-2-referencial',
      title: 'Referencial Aula 1.2',
      markdown_body: '# Aula',
      createdAt,
      updatedAt: createdAt,
    });
    await expect(getPublishedContent('aulas', 'aula-1-2-referencial')).resolves.toEqual({
      slug: 'aula-1-2-referencial',
      title: 'Referencial Aula 1.2',
      category: 'aulas',
      description: null,
      body: '# Aula',
      createdAt,
      updatedAt: createdAt,
    });
  });

  it('Lesson não vaza para a seção biblioteca', async () => {
    contentFindFirst.mockResolvedValue(null);
    await expect(getPublishedContent('biblioteca', 'qualquer')).resolves.toBeNull();
    expect(lessonFindFirst).not.toHaveBeenCalled();
  });

  it('ausente nas duas fontes → null (404 da página)', async () => {
    contentFindFirst.mockResolvedValue(null);
    lessonFindFirst.mockResolvedValue(null);
    await expect(getPublishedContent('aulas', 'nada')).resolves.toBeNull();
  });
});
