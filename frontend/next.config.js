const path = require('node:path');

const withBundleAnalyzer = require('@next/bundle-analyzer')({
  enabled: process.env.ANALYZE === 'true',
});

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
    ];
  },
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'Content-Security-Policy',
            value: [
              "default-src 'self'",
              // Next injeta <script> inline sem nonce; 'unsafe-eval' so o React de dev exige.
              `script-src 'self' 'unsafe-inline'${process.env.NODE_ENV === 'production' ? '' : " 'unsafe-eval'"} blob:`,
              "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
              "font-src 'self' https://fonts.gstatic.com data:",
              "img-src 'self' data: blob: https:",
              // Sem `http://[::1]:*`: IPv6 literal entre colchetes nao existe na gramatica de host-source da CSP;
              // o navegador o descartava e registrava erro de console em toda pagina. `localhost` ja cobre o loopback.
              // Sem `https:`/`ws:`/`wss:` irrestritos: em producao todos os fetches passam pelos route handlers BFF `'self'`.
              // Em dev, loopback/ws liberam HMR e portas locais do ecossistema.
              process.env.NODE_ENV === 'production'
                ? "connect-src 'self'"
                : "connect-src 'self' http://localhost:* http://127.0.0.1:* ws://localhost:* ws://127.0.0.1:*",
              "worker-src 'self' blob:",
              "frame-src 'self' blob: data: chrome-extension:",
              "object-src 'self' data: blob:",
              "base-uri 'self'",
              "form-action 'self'",
              "frame-ancestors 'self'",
            ].join('; '),
          },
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
