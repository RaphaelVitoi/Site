jest.mock('server-only', () => ({}));
jest.mock('next/navigation', () => ({ usePathname: () => '/templo/analytics' }));
jest.mock('@/auth', () => ({
  auth: jest.fn().mockResolvedValue({ user: { id: 'u1', email: 'op@exemplo.com' } }),
}));
jest.mock('@/lib/prisma', () => ({
  __esModule: true,
  default: {
    telemetryEvent: { findMany: jest.fn().mockResolvedValue([]) },
    vitoiPerspectiveMetric: { findMany: jest.fn() },
  },
}));
jest.mock('@/components/simulator/DashboardSOTADynamic', () => ({
  __esModule: true,
  default: () => <div data-testid="dashboard-sota" />,
}));

import { render, screen } from '@testing-library/react';
import prisma from '@/lib/prisma';
import AnalyticsPage from '../../app/(lab)/templo/analytics/page';

const metricFindMany = prisma.vitoiPerspectiveMetric.findMany as jest.Mock;

describe('AnalyticsPage — consumo de VitoiPerspectiveMetric (antes write-only)', () => {
  beforeEach(() => {
    metricFindMany.mockReset();
  });

  it('resume as métricas de perspectiva gravadas pela telemetria', async () => {
    metricFindMany.mockResolvedValue([
      { perspectiveUtility: 0.8, insolvencyCoefficient: 0.2 },
      { perspectiveUtility: 0.6, insolvencyCoefficient: null },
    ]);
    render(await AnalyticsPage());
    expect(screen.getByText(/Métricas de Perspectiva/i)).toBeTruthy();
    expect(screen.getByText(/0\.70/)).toBeTruthy();
    expect(screen.getAllByText(/2 métricas/i).length).toBeGreaterThan(0);
  });

  it('sem métricas, declara o vazio em vez de inventar zero', async () => {
    metricFindMany.mockResolvedValue([]);
    render(await AnalyticsPage());
    expect(screen.getByText(/nenhuma métrica de perspectiva/i)).toBeTruthy();
  });
});
