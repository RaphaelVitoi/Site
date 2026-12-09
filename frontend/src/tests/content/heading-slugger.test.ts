import { extractMarkdownToc } from '@/lib/heading-slugger';

/**
 * B1 (Operação Farol): o slug do TOC deve ser o slug do texto renderizado
 * pelo rehype-slug, que preserva underscores intrapalavra e dentro de spans
 * matemáticos (a anotação MathML do KaTeX contém o TeX-fonte). Casos reais
 * medidos nas 12 rotas afetadas.
 */
describe('heading-slugger: slug do TOC igual ao id renderizado', () => {
	it('preserva underscore intrapalavra fora de matemática', () => {
		const toc = extractMarkdownToc('## 1. O Axioma do EV do Fold (EV_fold ≠ 0)');
		expect(toc.map((item) => item.slug)).toEqual(['1-o-axioma-do-ev-do-fold-ev_fold--0']);
	});

	it('preserva underscore dentro de span matemático simples', () => {
		const toc = extractMarkdownToc('## 1. $ICM_{ev}$ (Métrica Estática)');
		expect(toc.map((item) => item.slug)).toEqual(['1-icm_ev-métrica-estática']);
	});

	it('preserva underscore de \\chi_{\\text{...}}', () => {
		const toc = extractMarkdownToc(
			'## 2.2 Modulação do Risk Premium pelo Coeficiente de Bounty ($\\chi_{\\text{bounty}}$)',
		);
		expect(toc.map((item) => item.slug)).toEqual([
			'22-modulação-do-risk-premium-pelo-coeficiente-de-bounty-chi_textbounty',
		]);
	});

	it('preserva underscore de \\mathbf{P}_{\\text{...}}', () => {
		const toc = extractMarkdownToc('### 2.1 A Matriz de Transição de Reassentamento ($\\mathbf{P}_{\\text{rebalance}}$)');
		expect(toc.map((item) => item.slug)).toEqual(['21-a-matriz-de-transição-de-reassentamento-mathbfp_textrebalance']);
	});

	it('preserva underscores de par matemático $H_1$ a $H_{12}$', () => {
		const toc = extractMarkdownToc('## 4. O Ledger Mestre das 12 Hipóteses Falsificáveis ($H_1$ a $H_{12}$)');
		expect(toc.map((item) => item.slug)).toEqual([
			'4-o-ledger-mestre-das-12-hipóteses-falsificáveis-h_1-a-h_12',
		]);
	});

	it('preserva underscore de bloco matemático EV_{\\text{...}} \\neq', () => {
		const toc = extractMarkdownToc('### TEOREMA 1: O Axioma do Baseline Dinâmico ($EV_{\\text{fold}} \\neq 0$)');
		expect(toc.map((item) => item.slug)).toEqual(['teorema-1-o-axioma-do-baseline-dinâmico-ev_textfold-neq-0']);
	});

	it('remove underscores de ênfase nas bordas das palavras', () => {
		const toc = extractMarkdownToc('## _Foo_ Bar');
		expect(toc.map((item) => item.text)).toEqual(['Foo Bar']);
		expect(toc.map((item) => item.slug)).toEqual(['foo-bar']);
	});

	// Ids abaixo lidos do pipeline renderizado real (unified + remark-gfm/math +
	// rehype-slug + rehype-katex, mesma ordem de SotaMarkdown) em sonda TEMP.
	it('alinha heading com display math $$...$$ ao id renderizado', () => {
		const toc = extractMarkdownToc('## 9. O Coeficiente $$\\chi_{\\text{bounty}}$$ de Bounty');
		expect(toc.map((item) => item.slug)).toEqual(['9-o-coeficiente-chi_textbounty-de-bounty']);
	});

	it('alinha heading com inline math $...$ ao id renderizado', () => {
		const toc = extractMarkdownToc('## 9. O Coeficiente $\\chi_{\\text{bounty}}$ de Bounty');
		expect(toc.map((item) => item.slug)).toEqual(['9-o-coeficiente-chi_textbounty-de-bounty']);
	});

	it('alinha heading com link no meio ao id renderizado', () => {
		const toc = extractMarkdownToc('## Veja [o manifesto](https://example.com/manifesto) completo');
		expect(toc.map((item) => item.slug)).toEqual(['veja-o-manifesto-completo']);
	});
});
