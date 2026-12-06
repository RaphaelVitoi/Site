import type { MetadataRoute } from 'next';
import { SITE_CONFIG } from '@/constants/site';

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: `${SITE_CONFIG.author} | Poker Racional SOTA`,
    short_name: 'Poker Racional',
    description:
      'Laboratório de ICM Pós-Flop, Geometria do Risco, Teoria da Perspectiva Matemática (PMev) e Motores GTO/CFR.',
    start_url: '/',
    display: 'standalone',
    background_color: '#07090f',
    theme_color: '#07090f',
    icons: [
      {
        src: '/favicon.svg',
        sizes: 'any',
        type: 'image/svg+xml',
      },
    ],
  };
}
