import { render, screen } from '@testing-library/react';
import { InsolvencyMatrix } from '../../components/simulator/InsolvencyMatrix';

jest.mock('recharts', () => {
  const React = jest.requireActual('react') as typeof import('react');
  const passthrough = ({ children }: { children?: React.ReactNode }) => React.createElement('div', null, children);
  return {
    ResponsiveContainer: passthrough,
    AreaChart: passthrough,
    Area: () => null,
    CartesianGrid: () => null,
    XAxis: () => null,
    YAxis: () => null,
    Tooltip: () => null,
  };
});

describe('InsolvencyMatrix — honestidade de dados', () => {
  it('sem streetMetrics, declara estado vazio em vez de desenhar dados fabricados', () => {
    render(<InsolvencyMatrix />);
    expect(screen.getByText(/sem métricas de insolvência ainda/i)).toBeTruthy();
    expect(screen.queryByText(/85\.0%/)).toBeNull();
  });

  it('com métricas em loading, declara cálculo em andamento', () => {
    render(<InsolvencyMatrix streetMetrics={[{ name: 'PRE', PM: 12, threshEq: 30, loading: true }]} />);
    expect(screen.getByText(/calculando métricas/i)).toBeTruthy();
  });

  it('com métricas reais, renderiza o gráfico', () => {
    const { container } = render(
      <InsolvencyMatrix
        streetMetrics={[
          { name: 'PRE', PM: 12.34, threshEq: 30, loading: false },
          { name: 'FLOP', PM: 9.5, threshEq: 40, loading: false },
        ]}
      />,
    );
    expect(screen.queryByText(/sem métricas/i)).toBeNull();
    expect(container.querySelector('[data-testid="insolvency-chart"]')).toBeTruthy();
  });
});
