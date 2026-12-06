/**
 * IDENTITY: Construtor de questoes da Bancada S1 Cascade.
 * PATH: frontend/src/app/(lab)/templo/s1-cascade/QuestionBuilder.tsx
 * ROLE: Composicao multi-pack + editor visual de questoes tipadas, sincronizado com o JSON bruto.
 * VERSION: v8.0 GOLD
 */

'use client';

import { useMemo, useState } from 'react';
import type { QuestionSpec, QuestionType, QuestionsMap } from './types';

export interface QuestionPackOption {
  readonly id: string;
  readonly label: string;
  readonly icon: string;
  readonly questions: QuestionsMap;
}

const MAX_QID_LENGTH = 64;
const QID_PATTERN = /^[A-Za-z0-9_-]{1,64}$/;

/** Mescla packs em ordem; qid colidente vira `{packId}__{qid}` (ate 64 chars). */
export function mergePacks(packs: ReadonlyArray<QuestionPackOption>, selectedIds: ReadonlyArray<string>): QuestionsMap {
  const merged: Record<string, QuestionSpec> = {};
  for (const id of selectedIds) {
    const pack = packs.find((p) => p.id === id);
    if (!pack) continue;
    for (const [qid, spec] of Object.entries(pack.questions)) {
      const key = qid in merged ? `${id}__${qid}`.slice(0, MAX_QID_LENGTH) : qid;
      merged[key] = spec;
    }
  }
  return merged;
}

function parseCriteria(type: QuestionType, raw: string): QuestionSpec['criteria'] | undefined | { error: string } {
  const lines = raw
    .split('\n')
    .map((l) => l.trim())
    .filter((l) => l.length > 0);
  if (type === 'noul') {
    const entries = lines.map((l) => l.split(':'));
    const record: Record<string, string> = {};
    for (const [k, ...rest] of entries) {
      const key = (k ?? '').trim();
      if (key === 'true' || key === 'false') record[key] = rest.join(':').trim();
    }
    return Object.keys(record).length > 0 ? record : undefined;
  }
  if (type === 'score') {
    return lines.length >= 2 ? lines : { error: 'score exige ao menos 2 niveis (1 por linha).' };
  }
  const record: Record<string, string> = {};
  for (const line of lines) {
    const idx = line.indexOf(':');
    if (idx <= 0) return { error: `choice: linha invalida "${line}" (use chave: descricao).` };
    record[line.slice(0, idx).trim()] = line.slice(idx + 1).trim();
  }
  return Object.keys(record).length >= 2 ? record : { error: 'choice exige ao menos 2 opcoes (chave: descricao).' };
}

function isCriteriaError(value: unknown): value is { error: string } {
  return typeof value === 'object' && value !== null && !Array.isArray(value) && 'error' in value;
}

const CRITERIA_HINTS: Record<QuestionType, string> = {
  choice: 'opcao: descricao (1 por linha, minimo 2)',
  score: 'nivel ordenado (1 por linha, minimo 2)',
  noul: 'true: descricao / false: descricao (opcional)',
};

interface QuestionBuilderProps {
  readonly packs: ReadonlyArray<QuestionPackOption>;
  readonly selectedPackIds: ReadonlyArray<string>;
  readonly questionsJson: string;
  readonly onPacksChange: (packIds: string[], json: string) => void;
  readonly onJsonChange: (json: string) => void;
}

export function QuestionBuilder({
  packs,
  selectedPackIds,
  questionsJson,
  onPacksChange,
  onJsonChange,
}: Readonly<QuestionBuilderProps>) {
  const [qid, setQid] = useState('');
  const [qtype, setQtype] = useState<QuestionType>('noul');
  const [instructions, setInstructions] = useState('');
  const [criteriaText, setCriteriaText] = useState('');
  const [formError, setFormError] = useState<string | null>(null);

  const current = useMemo<QuestionsMap | null>(() => {
    try {
      const parsed = JSON.parse(questionsJson) as unknown;
      if (typeof parsed !== 'object' || parsed === null || Array.isArray(parsed)) return null;
      return parsed as QuestionsMap;
    } catch {
      return null;
    }
  }, [questionsJson]);

  const togglePack = (id: string) => {
    const next = selectedPackIds.includes(id) ? selectedPackIds.filter((p) => p !== id) : [...selectedPackIds, id];
    if (next.length === 0) return;
    onPacksChange(next, JSON.stringify(mergePacks(packs, next), null, 2));
  };

  const removeQuestion = (id: string) => {
    if (!current) return;
    const next = Object.fromEntries(Object.entries(current).filter(([k]) => k !== id));
    onJsonChange(JSON.stringify(next, null, 2));
  };

  const addQuestion = () => {
    if (!current) {
      setFormError('JSON atual invalido; corrija antes de adicionar.');
      return;
    }
    const id = qid.trim();
    if (!QID_PATTERN.test(id)) {
      setFormError('id invalido (use [A-Za-z0-9_-], ate 64 chars).');
      return;
    }
    if (id in current) {
      setFormError(`id "${id}" ja existe.`);
      return;
    }
    if (instructions.trim() === '') {
      setFormError('instructions obrigatorio.');
      return;
    }
    const criteria = parseCriteria(qtype, criteriaText);
    if (isCriteriaError(criteria)) {
      setFormError(criteria.error);
      return;
    }
    const spec: QuestionSpec = {
      type: qtype,
      instructions: instructions.trim(),
      ...(criteria === undefined ? {} : { criteria }),
    };
    onJsonChange(JSON.stringify({ ...current, [id]: spec }, null, 2));
    setQid('');
    setInstructions('');
    setCriteriaText('');
    setFormError(null);
  };

  const criteriaHint = CRITERIA_HINTS[qtype];

  return (
    <div className="space-y-3">
      <fieldset className="m-0 flex min-w-0 flex-wrap gap-2 border-0 p-0" aria-label="Packs de questões">
        {packs.map((pack) => {
          const active = selectedPackIds.includes(pack.id);
          return (
            <button
              key={pack.id}
              type="button"
              aria-pressed={active}
              onClick={() => togglePack(pack.id)}
              className={`rounded-lg border px-3 py-1.5 font-mono text-[11px] font-bold transition-all ${
                active
                  ? 'border-violet-400/50 bg-violet-500/15 text-violet-200'
                  : 'text-text-muted border-white/10 bg-white/5 hover:text-white'
              }`}
            >
              <i className={`fa-solid ${pack.icon} mr-1.5`} />
              {pack.label}
            </button>
          );
        })}
      </fieldset>

      <textarea
        aria-label="Questões em JSON"
        value={questionsJson}
        onChange={(e) => onJsonChange(e.target.value)}
        rows={10}
        spellCheck={false}
        className="text-text-bright focus:border-accent-indigo w-full rounded-lg border border-white/10 bg-black/40 p-3 font-mono text-[11px] leading-relaxed focus:outline-none"
      />

      {current && (
        <div className="flex flex-wrap gap-1.5">
          {Object.entries(current).map(([id, spec]) => (
            <span
              key={id}
              className="inline-flex items-center gap-1.5 rounded border border-white/10 bg-white/5 px-2 py-1 font-mono text-[10px] text-cyan-200"
            >
              {id}
              <span className="text-text-muted">{spec.type}</span>
              <button
                type="button"
                aria-label={`Remover questão ${id}`}
                onClick={() => removeQuestion(id)}
                className="text-rose-300 hover:text-rose-200"
              >
                <i className="fa-solid fa-xmark" />
              </button>
            </span>
          ))}
        </div>
      )}

      <details className="rounded-lg border border-white/10 bg-white/5 p-3">
        <summary className="cursor-pointer font-mono text-xs font-bold text-white">
          <i className="fa-solid fa-plus mr-1.5 text-emerald-400" aria-hidden="true" />
          <span>Adicionar questão</span>
        </summary>
        <div className="mt-3 grid grid-cols-2 gap-3">
          <div>
            <label htmlFor="qb-id" className="text-text-muted mb-1 block font-mono text-xs">
              id
            </label>
            <input
              id="qb-id"
              type="text"
              value={qid}
              onChange={(e) => setQid(e.target.value)}
              placeholder="minha_questao"
              className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 font-mono text-xs focus:border-cyan-400 focus:outline-none"
            />
          </div>
          <div>
            <label htmlFor="qb-type" className="text-text-muted mb-1 block font-mono text-xs">
              tipo
            </label>
            <select
              id="qb-type"
              value={qtype}
              onChange={(e) => setQtype(e.target.value as QuestionType)}
              className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 text-xs focus:border-cyan-400 focus:outline-none"
            >
              <option value="noul">noul (verdadeiro/falso)</option>
              <option value="choice">choice (opções)</option>
              <option value="score">score (rubrica)</option>
            </select>
          </div>
          <div className="col-span-2">
            <label htmlFor="qb-instructions" className="text-text-muted mb-1 block font-mono text-xs">
              instructions
            </label>
            <input
              id="qb-instructions"
              type="text"
              value={instructions}
              onChange={(e) => setInstructions(e.target.value)}
              className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 px-3 py-1.5 font-mono text-xs focus:border-cyan-400 focus:outline-none"
            />
          </div>
          <div className="col-span-2">
            <label htmlFor="qb-criteria" className="text-text-muted mb-1 block font-mono text-xs">
              criteria — {criteriaHint}
            </label>
            <textarea
              id="qb-criteria"
              value={criteriaText}
              onChange={(e) => setCriteriaText(e.target.value)}
              rows={3}
              className="text-text-bright w-full rounded-lg border border-white/10 bg-black/40 p-2 font-mono text-[11px] focus:border-cyan-400 focus:outline-none"
            />
          </div>
        </div>
        {formError && (
          <div className="mt-2 rounded border border-rose-500/40 bg-rose-950/40 p-2 font-mono text-[10px] text-rose-300">
            {formError}
          </div>
        )}
        <button
          type="button"
          onClick={addQuestion}
          className="mt-3 rounded-lg border border-emerald-400/40 bg-emerald-500/10 px-3 py-1.5 font-mono text-xs font-bold text-emerald-200 hover:bg-emerald-500/20"
        >
          Adicionar ao JSON
        </button>
      </details>
    </div>
  );
}
