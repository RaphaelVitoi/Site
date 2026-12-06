import '@testing-library/jest-dom';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import manifest from '@/app/manifest';
import sitemap from '@/app/sitemap';
import { POST as canonicalPost } from '@/app/api/sota/canonical/route';
import { EngineCapabilitiesPanel } from '@/components/analytics/EngineCapabilitiesPanel';
import { TemploHubNavbar } from '@/components/analytics/TemploHubNavbar';
import { CanonicalLabContent } from '@/components/simulator/CanonicalLabContent';
import { SotaHubNavbar } from '@/components/simulator/SotaHubNavbar';
import TableOfContents from '@/components/ui/layout/TableOfContents';
import { ENCYCLOPEDIA_CATALOG } from '@/lib/encyclopedia-catalog';
import { loadEncyclopediaDocument } from '@/lib/encyclopedia';
import {
  buildPresetDeepSolverRange,
  computeLocalPmevHeatmap,
  solveAkqAnalytic,
  solveJandaMdfAnalytic,
} from '@/lib/canonical-solvers';

let mockPathname = '/simulador/distorcoes';

jest.mock('next/navigation', () => ({
  usePathname: () => mockPathname,
}));

jest.mock('next/server', () => ({
  NextResponse: {
    json: (body: unknown, init?: { status?: number; headers?: Record<string, string> }) => ({
      status: init?.status ?? 200,
      headers: init?.headers ?? {},
      json: async () => body,
    }),
  },
}));

jest.mock('@/auth', () => ({
  auth: jest.fn().mockResolvedValue(null),
}));

jest.mock('next-auth/jwt', () => ({
  getToken: jest.fn().mockResolvedValue(null),
}));

jest.mock('@/lib/server/auth-secret', () => ({
  resolveAuthSecret: () => 'test-secret',
}));

jest.mock('@/components/simulator/hooks/useSotaSync', () => ({
  useSotaSync: () => ({
    physics: {
      heroStack: 30,
      pot: 10,
      position: 'IP',
      referenceStatus: 'baseline',
    },
    updatePhysics: jest.fn(),
    isHydrated: true,
  }),
}));

describe('Navegação harmonizada, Sitemap, Manifest & Laboratório Canônico', () => {
  afterEach(() => {
    jest.restoreAllMocks();
  });

  it('sitemap inclui /templo, /simulador/canonico e todas as rotas públicas/lab, excluindo /dashboard', () => {
    const entries = sitemap();
    const urls = entries.map((e) => e.url);

    expect(urls.some((u) => u.endsWith('/simulador/distorcoes'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/simulador/gto-cfr'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/simulador/canonico'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/quiz'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/templo'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/templo/analytics'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/templo/gemma'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/templo/laya'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/templo/s1-cascade'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/biblioteca/falacia-das-pot-odds-e-perspectiva'))).toBe(true);
    expect(urls.some((u) => u.endsWith('/biblioteca/enciclopedia'))).toBe(true);
    for (const entry of ENCYCLOPEDIA_CATALOG) {
      expect(urls.some((u) => u.endsWith(`/biblioteca/enciclopedia/${entry.slug}`))).toBe(true);
    }

    expect(urls.some((u) => u.endsWith('/dashboard'))).toBe(false);
  });

  it('catálogo da Enciclopédia PMev carrega todas as 17 obras do SSOT sem erros de KaTeX', () => {
    expect(ENCYCLOPEDIA_CATALOG).toHaveLength(17);

    for (const entry of ENCYCLOPEDIA_CATALOG) {
      const doc = loadEncyclopediaDocument(entry.slug);
      expect(doc).not.toBeNull();
      expect(doc?.wordCount).toBeGreaterThan(200);
      expect(doc?.toc.length).toBeGreaterThan(0);
      expect(doc?.content).not.toContain(String.raw`\left{`);
      expect(doc?.content).not.toMatch(/\\text\{[^}]*(?<!\\)_/);
      expect(doc?.content).not.toMatch(/[EV]\^(?=[(\s_$])/);
    }
  });

  it('TableOfContents preserva acentos Unicode e gera slugs compatíveis com rehype-slug', () => {
    const md = [
      '## SEÇÃO I: Fundamentação & Equilíbrio',
      '### 1.1 A Não-Ergodicidade',
      '## SEÇÃO I: Fundamentação & Equilíbrio',
    ].join('\n');

    render(<TableOfContents content={md} />);
    const links = screen.getAllByRole('link');
    expect(links[0]).toHaveAttribute('href', '#seção-i-fundamentação--equilíbrio');
    expect(links[1]).toHaveAttribute('href', '#11-a-não-ergodicidade');
    expect(links[2]).toHaveAttribute('href', '#seção-i-fundamentação--equilíbrio-1');
  });

  it('manifest retorna metadados PWA coerentes com o tema SOTA', () => {
    const m = manifest();
    expect(m.short_name).toBe('Poker Racional');
    expect(m.start_url).toBe('/');
    expect(m.display).toBe('standalone');
    expect(Array.isArray(m.icons)).toBe(true);
  });

  it('SotaHubNavbar renderiza os 5 motores incluindo /simulador/canonico e marca aria-current', () => {
    mockPathname = '/simulador/canonico';
    render(<SotaHubNavbar />);

    expect(screen.getByRole('link', { name: /Motor Mestre/i })).toHaveAttribute('href', '/simulador');
    expect(screen.getByRole('link', { name: /Distorções ICM/i })).toHaveAttribute('href', '/simulador/distorcoes');
    expect(screen.getByRole('link', { name: /Laboratório CFR/i })).toHaveAttribute('href', '/simulador/gto-cfr');
    expect(screen.getByRole('link', { name: /Lab Canônico/i })).toHaveAttribute('aria-current', 'page');
    expect(screen.getByRole('link', { name: /Quiz SOTA/i })).toHaveAttribute('href', '/quiz');
  });

  it('TemploHubNavbar renderiza os 7 destinos incluindo Hub Templo e marca aria-current', () => {
    mockPathname = '/templo';
    render(<TemploHubNavbar />);

    expect(screen.getByRole('link', { name: /Hub Templo/i })).toHaveAttribute('aria-current', 'page');
    expect(screen.getByRole('link', { name: /Panóptico \(EV\)/i })).toHaveAttribute('href', '/templo/analytics');
    expect(screen.getByRole('link', { name: /Oráculo \(Gemma\)/i })).toHaveAttribute('href', '/templo/gemma');
    expect(screen.getByRole('link', { name: /Laya S1/i })).toHaveAttribute('href', '/templo/laya');
    expect(screen.getByRole('link', { name: /Cascata S1/i })).toHaveAttribute('href', '/templo/s1-cascade');
    expect(screen.getByRole('link', { name: /Telemetria AGN/i })).toHaveAttribute('href', '/dashboard');
    expect(screen.getByRole('link', { name: /Documentos/i })).toHaveAttribute('href', '/dashboard/files');
  });

  it('POST /api/sota/canonical rejeita solver fora da allowlist com HTTP 400', async () => {
    const fakeReq = {
      url: 'http://localhost:3000/api/sota/canonical',
      headers: new Headers(),
      json: async () => ({ solver: 'unknown-solver', payload: {} }),
    } as unknown as Request;

    const resp = await canonicalPost(fakeReq);
    expect(resp.status).toBe(400);
    const body = await resp.json();
    expect(body.status).toBe('ERROR');
    expect(body.error).toMatch(/Solver canônico inválido/i);
  });

  it('motores analíticos locais produzem equilíbrio AKQ, MDF multiway e Heatmap 13x13 consistentes', () => {
    const akq = solveAkqAnalytic(100, 50);
    expect(akq.hero_bluff_queen_freq).toBeCloseTo(1 / 3, 5);
    expect(akq.villain_call_king_freq).toBeCloseTo(2 / 3, 5);

    const mdf = solveJandaMdfAnalytic(10, 10, 2);
    expect(mdf.alpha).toBeCloseTo(0.5, 5);
    expect(mdf.mdf_percentage).toBe(50);
    expect(mdf.is_multiway).toBe(true);

    const hm = computeLocalPmevHeatmap({
      deepsolver_range: buildPresetDeepSolverRange(),
      pot: 4.5,
      call_amount: 2.2,
      bubble_factor: 1.85,
      stack_bb: 22,
      position: 'CO',
      loss_aversion_lambda: 2.25,
    });
    expect(hm.cells).toHaveLength(169);
    expect(hm.pmev_threshold).toBeGreaterThan(0);
    expect(hm.pmev_threshold).toBeLessThan(1);
  });

  it('CanonicalLabContent renderiza Heatmap 13x13 e alterna abas com fallback honesto', async () => {
    globalThis.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 401,
      json: async () => ({ status: 'ERROR', error: 'sessão exigida.' }),
    }) as jest.Mock;

    render(<CanonicalLabContent />);

    await waitFor(() => {
      expect(screen.getByText(/Matriz Comparativa 13×13/i)).toBeInTheDocument();
    });
    expect(screen.getByText(/Analítico Local \(Fechado\)/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /AKQ & Clairvoyance/i }));
    await waitFor(() => {
      expect(screen.getByText(/Jogo AKQ Discreto/i)).toBeInTheDocument();
    });
  });

  it('EngineCapabilitiesPanel consome /api/v1/engine-capabilities e exibe manifesto sem fabricar dados', async () => {
    globalThis.fetch = jest.fn().mockResolvedValue({
      ok: true,
      json: async () => ({
        status: 'SUCCESS',
        runtime_probe_performed: false,
        manifest: {
          manifest_version: '1.0.0',
          updated_at: '2026-11-05',
          capabilities: [
            {
              engine_id: 'cfr-plus-regret-matching',
              display_name: 'CFR+ Regret-Matching Primitive',
              family: 'cfr',
              implementation_level: 'primitive',
              runtime_availability: 'code-available',
              runtimes: ['python', 'typescript'],
              safe_label: 'Primitiva iterativa CFR+',
              api_routes: ['/api/v1/game-theory/cfr/solve'],
            },
          ],
        },
      }),
    }) as jest.Mock;

    render(<EngineCapabilitiesPanel />);

    await waitFor(() => {
      expect(screen.getByText('CFR+ Regret-Matching Primitive')).toBeInTheDocument();
    });
    expect(screen.getByText(/Probe de runtime: não executado/i)).toBeInTheDocument();
  });

  it('EngineCapabilitiesPanel exibe erro honesto quando gateway falha', async () => {
    globalThis.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 503,
      json: async () => ({
        status: 'ERROR',
        error: 'Engine Capabilities: backend inalcançável.',
      }),
    }) as jest.Mock;

    render(<EngineCapabilitiesPanel />);

    await waitFor(() => {
      expect(screen.getByText(/Engine Capabilities: backend inalcançável/i)).toBeInTheDocument();
    });
  });
});
