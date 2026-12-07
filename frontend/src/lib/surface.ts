/**
 * SOTA: Arquitetura de Superfícies & Temas
 * Desde a O2 (Goldfish), Header/Footer/SotaBackground leem a superfície do
 * SurfaceContext provido pelo shell do segmento. Este módulo resta para a
 * única leitura por pathname que resta por desenho: o shell do grupo
 * `(public)` (misto) resolver editorial × cockpit, e a barra de progresso.
 */

export const LIGHT_EDITORIAL_ROUTES = ['/', '/quem-sou'] as const;

/**
 * Retorna true se o pathname atual corresponder a uma superfície editorial clara.
 */
export function isLightPage(pathname: string | null | undefined): boolean {
  if (!pathname) return false;
  return pathname === '/' || pathname === '/quem-sou';
}

/**
 * Retorna true se o pathname corresponder a uma página de leitura/conteúdo longo
 * (Biblioteca ou Aulas) que exibe a barra de progresso de leitura.
 */
export function isReadingContentPage(pathname: string | null | undefined): boolean {
  if (!pathname) return false;
  return pathname.startsWith('/biblioteca/') || pathname.startsWith('/aulas/');
}
