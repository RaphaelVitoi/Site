import rawEvidenceBundle from '../../../../data/pmev_evidence_bundle.v1.json';
import { getBenchmarkHubData } from '@/lib/pmev-benchmark-hub';
import { PMEV_EVIDENCE_SCHEMA, parsePmevEvidenceBundle } from '@/lib/pmevEvidenceContract';

describe('pmev-evidence-bundle/v1 contract & hub integration', () => {
  it('validates the live HM2 + solvers evidence bundle with 10 evidencia_reproduzivel + 2 evidencia_computacional (H2/H11)', () => {
    const parsed = parsePmevEvidenceBundle(rawEvidenceBundle);
    expect(parsed.schema).toBe(PMEV_EVIDENCE_SCHEMA);
    expect(parsed.hypotheses).toHaveLength(12);
    expect(parsed.funnel.tourneydata_distinct).toBeGreaterThan(0);
    expect(parsed.funnel.eligible_nlhe_total).toBeGreaterThan(0);

    const byId = Object.fromEntries(parsed.hypotheses.map((h) => [h.id, h]));
    expect(byId.H2?.estado_evidencia).toBe('evidencia_computacional');
    expect(byId.H2?.verdict).toBe('corroborada');
    expect(byId.H11?.estado_evidencia).toBe('evidencia_computacional');
    expect(byId.H11?.verdict).toBe('corroborada');
    expect(parsed.hypotheses.filter((h) => h.estado_evidencia === 'evidencia_reproduzivel')).toHaveLength(10);
    expect(parsed.hypotheses.filter((h) => h.estado_evidencia === 'evidencia_computacional')).toHaveLength(2);

    const serialized = JSON.stringify(parsed);
    expect(serialized).not.toMatch(/Dealt to|Seat \d+:|Tournament #/);
  });

  it('exposes parsed evidenceBundle inside getBenchmarkHubData()', () => {
    const hub = getBenchmarkHubData();
    expect(hub.evidenceBundle.schema).toBe(PMEV_EVIDENCE_SCHEMA);
    expect(hub.evidenceBundle.bundle_sha256.length).toBeGreaterThanOrEqual(16);
  });

  it('rejects tampered bundle schema or truncated hypotheses', () => {
    expect(() => parsePmevEvidenceBundle({ ...rawEvidenceBundle, schema: 'wrong/v0' })).toThrow(/schema/i);
    expect(() =>
      parsePmevEvidenceBundle({ ...rawEvidenceBundle, hypotheses: rawEvidenceBundle.hypotheses.slice(0, 5) }),
    ).toThrow(/12/);
  });
});
