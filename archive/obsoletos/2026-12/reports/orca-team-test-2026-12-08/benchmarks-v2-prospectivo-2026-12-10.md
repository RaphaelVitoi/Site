# Coletor prospectivo R2 — hops da missao (gerado pelo coletor, nao editar a mao)

- Gerado em 2026-12-10T22:47:42Z por benchmarks-v2-coletor-prospectivo.py sobre
  os runs run_7d4f2e28b308.
- Denominador: tasks vistas nos runs = 5; linhas prospectivas emitidas = 2; fora
  do escopo/sem dispatch nesta coleta = 3: task_8db8a2b2958b, task_cbc72a77ba49,
  task_f74c7c6be9a6
- Recuperabilidade por hop (denominador = hops despachados nestes runs com
  dispatch registrado):
- `msg_b7ea40b9182d` task=task_dc332f291a2e dispatch=None
  recuperabilidade=3carimbos parede_s=218 fila_s=30 execucao_s=188
- `task_828060c64c9e` task=task_828060c64c9e dispatch=ctx_b06e92af905b
  recuperabilidade=parcial parede_s=None fila_s=None execucao_s=None
- Totais: linhas=2 por classe-recuperabilidade: {'3carimbos': 1, 'parcial': 1}
- Identidade fila+execucao=parede (tol<=1s) conferivel nas linhas 3carimbos;
  demais linhas com null declarados em unknown_motivos.
