import { fireEvent, render, screen } from '@testing-library/react';
import { useState } from 'react';
import type { ActiveTool } from '../../components/simulator/MasterSimulator';
import SimulatorNavigation from '../../components/simulator/ui/SimulatorNavigation';

function Harness() {
  const [tool, setTool] = useState<ActiveTool>('scenario');
  return <SimulatorNavigation activeTool={tool} onSelectTool={setTool} />;
}

test('tool tabs support keyboard selection with a single tab stop', () => {
  render(<Harness />);
  const list = screen.getByRole('tablist', { name: 'Ferramentas do simulador' });
  expect(list).toBeDefined();
  const initial = screen.getByRole('tab', { name: 'Cenário — comece aqui: monte o spot' });
  fireEvent.keyDown(initial, { key: 'ArrowRight' });
  const next = screen.getByRole('tab', { name: 'PMev — Perspectiva Matemática' });
  expect(next.getAttribute('aria-selected')).toBe('true');
  expect(document.activeElement).toBe(next);
  expect(initial.tabIndex).toBe(-1);
  fireEvent.keyDown(next, { key: 'End' });
  const last = screen.getByRole('tab', { name: 'CFR & IA' });
  expect(document.activeElement).toBe(last);
  fireEvent.keyDown(last, { key: 'ArrowRight' });
  expect(document.activeElement).toBe(initial);
});

test('abas pertencem ao tablist sem grupo intermediario (axe aria-required-*)', () => {
  render(<Harness />);
  const list = screen.getByRole('tablist', { name: 'Ferramentas do simulador' });
  // fieldset tem role group implicito: interposto entre tablist e tabs,
  // quebra a propriedade exigida pelo padrao de abas (critico no axe).
  expect(list.querySelector('fieldset')).toBeNull();
  for (const tab of screen.getAllByRole('tab')) {
    expect(list.contains(tab)).toBe(true);
  }
});

test('usa a classe canonica min-h-11 nos botoes de aba', () => {
  render(<Harness />);
  const tab = screen.getByRole('tab', { name: 'Cenário — comece aqui: monte o spot' });
  expect(tab.className).toContain('min-h-11');
  expect(tab.className).not.toContain('min-h-[44px]');
});
