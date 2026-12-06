/**
 * Gera slugs compatíveis com `rehype-slug` / `github-slugger` preservando
 * acentuação Unicode (ex.: português `ç`, `ã`, `é`) e deduplicando títulos repetidos.
 */
export function createHeadingSlugger() {
  const occurrences: Record<string, number> = Object.create(null);

  return (value: string): string => {
    const base = value
      .toLowerCase()
      .replaceAll(/[^\p{L}\p{N}_ -]/gu, '')
      .replaceAll(' ', '-');

    let result = base;
    while (Object.prototype.hasOwnProperty.call(occurrences, result)) {
      occurrences[base] = (occurrences[base] ?? 0) + 1;
      result = `${base}-${occurrences[base]}`;
    }
    occurrences[result] = 0;
    return result;
  };
}
