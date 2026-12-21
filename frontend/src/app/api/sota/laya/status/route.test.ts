/** @jest-environment node */
jest.mock('server-only', () => ({}));
jest.mock('@/lib/server/operator-gateway', () => ({
	requireOperatorSession: jest.fn().mockResolvedValue({
		ok: true,
		requestId: 'test-req',
		session: { user: { id: 'op-1', email: 'operator@example.com' } },
	}),
}));
import { GET } from './route';

describe('API SOTA Laya Status: verificação de integridade dos pesos', () => {
	it('retorna resposta estruturada de status com campos obrigatórios', async () => {
		const response = await GET();
		const json = await response.json();

		expect(response.status).toBe(200);
		expect(json.status).toMatch(/ONLINE|OFFLINE/);
		expect(typeof json.weights_loaded).toBe('boolean');
		expect(json.model).toBe('multilingual');
		expect(json.canonical_repo).toBe('convaiinnovations/laya-multilingual');
	});
});
