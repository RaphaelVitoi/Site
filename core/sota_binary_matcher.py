"""
SOTA High-Performance Binary Search & Context Resolution Engine
Protocol Chico SOTA v7.0 GOLD - Raymond Hill (uBOL) Algorithmic Port for Python / Nexus
"""

# STATUS (auditoria de routing 2026-12-09): motor sem consumidor de runtime.
# Existe como matcher de binários SOTA sustentado por teste de engines core.
# Uso-zero != valor-zero (§8.6): promover = ligar um consumidor real
# nomeado e remover este selo; até lá, testes são o consumidor declarado.

from __future__ import annotations


def sort_key(s: str) -> tuple[int, str]:
    """Chave canonica de ordenacao: Comprimento ascendente, depois ordem alfabetica."""
    return (len(s), s)


def binary_search_length_lex(haystack: list[str], needle: str, high: int | None = None) -> int:
    """
    Executa busca binaria de alta precisao baseada em comprimento e ordem lexicografica.
    """
    low = 0
    mid = 0
    high_idx = len(haystack) if high is None else high
    needle_len = len(needle)

    while low < high_idx:
        mid = (low + high_idx) >> 1  # 1-cycle bitwise right shift
        candidate = haystack[mid]
        d = needle_len - len(candidate)

        if d == 0:
            if needle == candidate:
                return mid
            d = -1 if needle < candidate else 1

        if d < 0:
            high_idx = mid
        else:
            low = mid + 1

    return ~mid


def compute_domain_hierarchy(hostname: str) -> list[str]:
    """
    Decompoe um hostname hierarquicamente em sufixos e coringas.
    Ex: 'app.sub.gemini.google.com' -> ['app.sub.gemini.google.com', 'sub.gemini.google.com', 'gemini.google.com', 'google.com', 'com', '*']
    """
    clean_hn = hostname.split(":")[0] if ":" in hostname else hostname
    if not clean_hn:
        return []

    hns = [clean_hn]
    pos = 0
    while True:
        pos = clean_hn.find(".", pos)
        if pos == -1:
            break
        pos += 1
        hns.append(clean_hn[pos:])

    hns.append("*")
    return hns


if __name__ == "__main__":
    TARGET_DOMAIN = "gemini.google.com"
    test_domains = ["api.gemini.google.com", TARGET_DOMAIN, "google.com", "com", "*"]
    sorted_domains = sorted(test_domains, key=sort_key)

    idx = binary_search_length_lex(sorted_domains, TARGET_DOMAIN)
    print(f"Lista Ordenada: {sorted_domains}")
    print(f"Index de '{TARGET_DOMAIN}': {idx} (Item encontrado: {sorted_domains[idx]})")
    assert idx >= 0
    assert sorted_domains[idx] == TARGET_DOMAIN
    print("SOTA Binary Engine Python: 100% Validado.")
