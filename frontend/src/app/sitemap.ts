import type { MetadataRoute } from 'next';
import { ROUTES } from '@/constants/routes';
import { SITE_CONFIG } from '@/constants/site';
import { ENCYCLOPEDIA_CATALOG } from '@/lib/encyclopedia-catalog';
import { EDITORIAL_ARTICLES, articlePath } from '@/lib/editorial-catalog';

export default function sitemap(): MetadataRoute.Sitemap {
  const base = SITE_CONFIG.baseUrl;
  const now = new Date();

  // Deriva do catálogo SSOT (O3): só artigos com página física entram no sitemap.
  const libraryRoutes = EDITORIAL_ARTICLES.filter((article) => article.physical).map((article) => ({
    url: `${base}${articlePath(article.slug)}`,
    lastModified: now,
    changeFrequency: 'monthly' as const,
    priority: 0.8,
  }));

  // Mapeia aulas
  const classesRoutes = Object.values(ROUTES.AULAS).map((route) => ({
    url: `${base}${route}`,
    lastModified: now,
    changeFrequency: 'monthly' as const,
    priority: 0.9,
  }));

  // '/templo*' NÃO entra: é área do operador — crawler receberia só o
  // redirect para /login (mesma regra de /dashboard, auditoria 2026-12-09).
  // '/login' também fica fora intencionalmente (mesma família templo/dashboard).

  // Mapeia as 17 obras canônicas da Enciclopédia & Tratados PMev (SSOT)
  const encyclopediaRoutes = ENCYCLOPEDIA_CATALOG.map((entry) => ({
    url: `${base}${ROUTES.ENCICLOPEDIA}/${entry.slug}`,
    lastModified: now,
    changeFrequency: 'monthly' as const,
    priority: 0.85,
  }));

  return [
    { url: base, lastModified: now, changeFrequency: 'weekly', priority: 1 },
    {
      url: `${base}${ROUTES.QUEM_SOU}`,
      lastModified: now,
      changeFrequency: 'monthly',
      priority: 0.7,
    },
    {
      url: `${base}${ROUTES.BIBLIOTECA}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.8,
    },
    {
      url: `${base}${ROUTES.ENCICLOPEDIA}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.9,
    },
    {
      url: `${base}${ROUTES.BENCHMARK_PMEV}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.9,
    },
    {
      url: `${base}${ROUTES.SIMULADOR}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.9,
    },
    {
      url: `${base}${ROUTES.SIMULADOR_AUDITOR}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.9,
    },
    {
      url: `${base}${ROUTES.SIMULADOR_DISTORCOES}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.85,
    },
    {
      url: `${base}${ROUTES.SIMULADOR_GTO}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.85,
    },
    {
      url: `${base}${ROUTES.SIMULADOR_CANONICO}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.85,
    },
    {
      url: `${base}${ROUTES.QUIZ}`,
      lastModified: now,
      changeFrequency: 'weekly',
      priority: 0.8,
    },
    ...libraryRoutes,
    ...encyclopediaRoutes,
    ...classesRoutes,
  ];
}
