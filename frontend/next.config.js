const path = require('node:path');

// Lazy (O1 Goldfish 2026-12-07): o pacote não é devDep permanente; só carrega sob ANALYZE=true.
const withBundleAnalyzer =
  process.env.ANALYZE === 'true' ? require('@next/bundle-analyzer')({ enabled: true }) : (config) => config;

const allowedDevOrigins = [
  'localhost',
  '127.0.0.1',
  ...(process.env.ALLOWED_DEV_ORIGINS ? process.env.ALLOWED_DEV_ORIGINS.split(',').map((s) => s.trim()) : []),
];

/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'standalone',
  allowedDevOrigins,
  reactStrictMode: true,
  poweredByHeader: false,
  compress: true, // SOTA: Native Gzip/Brotli compression in production and edge
  devIndicators: false,
  // Avatares dos provedores OAuth configurados em src/auth.ts, exibidos via next/image (FE-13).
  // O otimizador serve a imagem pela propria origem, o que tambem a mantem compativel com o COEP.
  images: {
    remotePatterns: [
      { protocol: 'https', hostname: 'lh3.googleusercontent.com' },
      { protocol: 'https', hostname: 'cdn.discordapp.com' },
    ],
  },
  turbopack: {
    root: path.resolve(__dirname, '..'),
  },
  agentRules: false,
  experimental: {
    mcpServer: false,
    optimizePackageImports: ['recharts'],
  },
  async redirects() {
    return [
      {
        source: '/artigos/estado-da-arte',
        destination: '/biblioteca/estado-da-arte',
        permanent: true,
      },
      {
        source: '/artigos/prospect-theory-icm',
        destination: '/biblioteca/teoria-da-perspectiva',
        permanent: true,
      },
      {
        source: '/artigos/smart-sniper',
        destination: '/biblioteca/smart-sniper',
        permanent: true,
      },
      {
        source: '/artigos/validacao-smart-sniper',
        destination: '/biblioteca/validacao-smart-sniper',
        permanent: true,
      },
      {
        source: '/psicologia-hs',
        destination: '/biblioteca/psicologia-high-stakes',
        permanent: true,
      },
      {
        source: '/biblioteca/estado-da-arte-2025',
        destination: '/biblioteca/estado-da-arte',
        permanent: true,
      },
      {
        source: '/biblioteca/protocolo-smart-sniper',
        destination: '/biblioteca/smart-sniper',
        permanent: true,
      },
      {
        source: '/biblioteca/amortizacao-de-edge',
        destination: '/biblioteca/insolvencia-das-pot-odds',
        permanent: true,
      },
      // O1 Goldfish 2026-12-07: URLs antigas documentadas em ROUTES.md que estavam sem redirect (404).
      {
        source: '/aula-icm',
        destination: '/aulas/icm-masterclass',
        permanent: true,
      },
      {
        source: '/aula-1-2',
        destination: '/aulas/icm-pos-flop',
        permanent: true,
      },
      {
        source: '/conceitos-icm',
        destination: '/aulas/conceitos-icm',
        permanent: true,
      },
      {
        source: '/leitura-icm',
        destination: '/aulas/leitura-icm',
        permanent: true,
      },
      {
        source: '/tools/simulador',
        destination: '/simulador',
        permanent: true,
      },
    ];
  },
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          // CSP inteira é emitida pelo proxy com nonce por requisição (O6) — duas políticas
          // somadas se intersectam e o default-src daqui bloquearia os scripts do Next.
          {
            key: 'X-Content-Type-Options',
            value: 'nosniff',
          },
          {
            key: 'X-Frame-Options',
            value: 'SAMEORIGIN',
          },
          {
            key: 'Referrer-Policy',
            value: 'strict-origin-when-cross-origin',
          },
          {
            key: 'Cross-Origin-Opener-Policy',
            value: 'same-origin',
          },
          {
            key: 'Cross-Origin-Embedder-Policy',
            value: 'require-corp',
          },
          {
            key: 'Strict-Transport-Security',
            value: 'max-age=63072000; includeSubDomains; preload',
          },
          {
            key: 'Permissions-Policy',
            value: 'camera=(), geolocation=(), payment=(), usb=(), interest-cohort=()',
          },
        ],
      },
      {
        source: '/wasm/(.*)',
        headers: [
          {
            key: 'Content-Type',
            value: 'application/wasm',
          },
          {
            key: 'Cache-Control',
            value: 'public, max-age=31536000, immutable',
          },
        ],
      },
    ];
  },
  webpack: (config, { dev }) => {
    if (dev) {
      // SOTA: Blindagem do Watchpack para evitar o escaneamento de arquivos do sistema
      config.watchOptions = {
        ignored: [
          '**/node_modules/**',
          '**/.git/**',
          '**/.next/**',
          '**/C:/Users/**',
          '**/C:/Program Files/**',
          '**/C:/Windows/**',
          '**/AppData/**',
        ],
      };
    }
    return config;
  },
};

module.exports = withBundleAnalyzer(nextConfig);
