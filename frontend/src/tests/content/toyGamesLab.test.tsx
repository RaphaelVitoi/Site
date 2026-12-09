import { fireEvent, render, screen } from '@testing-library/react';
import ToyGamesLab from '../../content/interativo/toy_games_page';

describe('ToyGamesLab (embed interativo do artigo toy-games)', () => {
  it('monta como seção embutível: sem <main> próprio e sem h1 duplicado', () => {
    render(<ToyGamesLab />);
    expect(screen.queryByRole('main')).toBeNull();
    expect(screen.queryByRole('heading', { level: 1 })).toBeNull();
  });

  it('declara o modelo como didático-linear, não solver', () => {
    render(<ToyGamesLab />);
    expect(screen.getByText(/modelo didático/i)).toBeTruthy();
  });

  it('troca de cenário atualiza o palco', () => {
    render(<ToyGamesLab />);
    fireEvent.click(screen.getByRole('button', { name: /Pacto Silencioso/ }));
    expect(screen.getAllByText(/O Pacto Silencioso/).length).toBeGreaterThan(0);
  });
});
