import '@testing-library/jest-dom';
import { fireEvent, render, screen, within } from '@testing-library/react';
import * as React from 'react';
import { useSession } from 'next-auth/react';
import Header from '@/components/ui/layout/Header';

jest.mock('next/navigation', () => ({
  usePathname: () => '/',
}));

jest.mock('next-auth/react', () => ({
  useSession: jest.fn(() => ({ data: null, status: 'unauthenticated' })),
  signIn: jest.fn(),
  signOut: jest.fn(),
  getProviders: jest.fn(async () => ({})),
}));

const mockUseSession = useSession as jest.MockedFunction<typeof useSession>;

jest.mock('next/link', () => {
  const MockLink = React.forwardRef<HTMLAnchorElement, React.AnchorHTMLAttributes<HTMLAnchorElement>>(
    ({ href, children, ...rest }, ref) => (
      <a href={href} ref={ref} {...rest}>
        {children}
      </a>
    ),
  );
  MockLink.displayName = 'MockLink';
  return MockLink;
});

function renderDesktopNav() {
  render(<Header />);
  const nav = screen.getByRole('navigation', { name: 'Navegação principal' });
  const trigger = within(nav).getByRole('link', { name: 'Motores' });
  const firstItem = within(nav).getByRole('link', { name: /Simulador Mestre/ });
  const panel = firstItem.closest('.sota-submenu-panel');
  if (!panel) throw new Error('painel do submenu Motores nao encontrado');
  return { nav, trigger, firstItem, panel };
}

test('mouseEnter no li estrutural nao abre; no trigger interativo abre (S6847)', () => {
  const { trigger, panel } = renderDesktopNav();
  const item = trigger.closest('li');
  if (!item) throw new Error('li do item Motores nao encontrado');

  fireEvent.mouseEnter(item);
  expect(panel.classList.contains('block')).toBe(false);
  expect(trigger.getAttribute('aria-expanded')).toBe('false');

  fireEvent.mouseEnter(trigger);
  expect(panel.classList.contains('block')).toBe(true);
  expect(trigger.getAttribute('aria-expanded')).toBe('true');
});

test('sair do trigger para o painel mantem aberto; sair do item fecha', () => {
  const { trigger, firstItem, panel } = renderDesktopNav();

  fireEvent.mouseEnter(trigger);
  expect(panel.classList.contains('block')).toBe(true);

  fireEvent.mouseLeave(trigger, { relatedTarget: firstItem });
  expect(panel.classList.contains('block')).toBe(true);

  fireEvent.mouseLeave(firstItem, { relatedTarget: document.body });
  expect(panel.classList.contains('block')).toBe(false);
});

test('foco no trigger abre e blur para fora fecha', () => {
  const { nav, trigger, panel } = renderDesktopNav();
  const outside = within(nav).getByRole('link', { name: 'Biblioteca' });

  fireEvent.focus(trigger);
  expect(panel.classList.contains('block')).toBe(true);

  fireEvent.blur(trigger, { relatedTarget: outside });
  expect(panel.classList.contains('block')).toBe(false);
});

test('Escape num item do submenu fecha e devolve o foco ao trigger', () => {
  const { trigger, firstItem, panel } = renderDesktopNav();

  fireEvent.mouseEnter(trigger);
  expect(panel.classList.contains('block')).toBe(true);

  fireEvent.keyDown(firstItem, { key: 'Escape' });
  expect(panel.classList.contains('block')).toBe(false);
  expect(document.activeElement).toBe(trigger);
});

test('pointermove sobre a ponte do painel mantem aberto; para fora do item fecha', () => {
  const { trigger, panel } = renderDesktopNav();

  fireEvent.mouseEnter(trigger);
  expect(panel.classList.contains('block')).toBe(true);

  fireEvent.pointerMove(panel);
  expect(panel.classList.contains('block')).toBe(true);

  fireEvent.pointerMove(document.body);
  expect(panel.classList.contains('block')).toBe(false);
});

test('pointermove para fora nao fecha com foco dentro do submenu', () => {
  const { trigger, firstItem, panel } = renderDesktopNav();

  fireEvent.mouseEnter(trigger);
  firstItem.focus();
  expect(document.activeElement).toBe(firstItem);

  fireEvent.pointerMove(document.body);
  expect(panel.classList.contains('block')).toBe(true);
});

test('ArrowDown no trigger abre e foca o primeiro item', () => {
  const { trigger, firstItem, panel } = renderDesktopNav();

  fireEvent.keyDown(trigger, { key: 'ArrowDown' });
  expect(panel.classList.contains('block')).toBe(true);
  expect(document.activeElement).toBe(firstItem);
});

describe('escopo do menu Inteligência (área do operador)', () => {
  afterEach(() => {
    mockUseSession.mockReturnValue({ data: null, status: 'unauthenticated' } as never);
  });

  test('anônimo não vê o menu Inteligência (links do operador)', () => {
    render(<Header />);
    const nav = screen.getByRole('navigation', { name: 'Navegação principal' });
    expect(within(nav).queryByRole('link', { name: 'Inteligência' })).toBeNull();
  });

  test('usuário autenticado vê o menu Inteligência', () => {
    mockUseSession.mockReturnValue({
      data: { user: { email: 'leitor@exemplo.com' } },
      status: 'authenticated',
    } as never);
    render(<Header />);
    const nav = screen.getByRole('navigation', { name: 'Navegação principal' });
    expect(within(nav).getByRole('link', { name: 'Inteligência' })).toBeTruthy();
  });
});
