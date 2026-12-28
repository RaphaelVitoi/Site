"""Helper fail-fast para montar, validar (.husky/commit-msg) e executar commits SOTA.

Valida titulo Conventional Commits, comprimento, coerencia autor/Assinatura e
todos os campos obrigatorios EXECUTANDO o proprio ``.husky/commit-msg`` via ``sh``
(sem duplicar a regra) em < 0,2 s -- antes dos portoes lentos de pre-commit.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from datetime import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

__all__ = [
    "carregar_identidade",
    "localizar_sh",
    "main",
    "montar_mensagem_commit",
    "validar_com_hook_commit_msg",
]


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _garantir_pwsh_no_path(env: dict[str, str]) -> dict[str, str]:
    local_app_data = env.get("LOCALAPPDATA") or os.environ.get("LOCALAPPDATA")
    if not local_app_data:
        return env
    pwsh_dir = Path(local_app_data) / "Programs" / "PowerShell" / "7"
    if pwsh_dir.is_dir():
        cur_path = env.get("PATH", "")
        if str(pwsh_dir).lower() not in cur_path.lower():
            env = {**env, "PATH": f"{pwsh_dir}{os.pathsep}{cur_path}" if cur_path else str(pwsh_dir)}
    return env


def localizar_sh() -> str | None:
    """Localiza um interpretador POSIX ``sh``/``bash`` fora de ``WindowsApps``."""
    candidatos = (
        Path(r"C:\Program Files\Git\bin\sh.exe"),
        Path(r"C:\Program Files\Git\bin\bash.exe"),
        Path(r"C:\Program Files\Git\usr\bin\sh.exe"),
        Path(r"C:\Program Files\Git\usr\bin\bash.exe"),
        Path(r"C:\Program Files (x86)\Git\bin\sh.exe"),
    )
    for cand in candidatos:
        if cand.is_file():
            return str(cand)
    for cmd in ("sh", "bash"):
        encontrado = shutil.which(cmd)
        if encontrado and "WindowsApps" not in encontrado:
            return encontrado
    return None


def carregar_identidade(
    nome_ou_modelo: str,
    catalogo_path: Path | None = None,
) -> dict[str, str]:
    """Resolve identidade canonica por ``nome`` ou ``modelo`` (case-insensitive)."""
    path = catalogo_path if catalogo_path is not None else _repo_root() / "data" / "agent_identities.json"
    dados = json.loads(path.read_text(encoding="utf-8"))
    alvo = nome_ou_modelo.strip().lower()
    if not alvo:
        raise ValueError("Identidade vazia; informe nome ou modelo canonico.")
    for item in dados.get("canonicas", []):
        nome = str(item.get("nome", ""))
        modelo = str(item.get("modelo", ""))
        if nome.lower() == alvo or modelo.lower() == alvo:
            return {
                "nome": nome,
                "email": str(item.get("email", "")),
                "veiculo": str(item.get("veiculo", "")),
                "modelo": modelo,
                "tier": str(item.get("tier", "")),
            }
    raise ValueError(f"Identidade '{nome_ou_modelo}' nao encontrada em {path}.")


def _obter_tree_sha(repo_root: Path) -> str:
    res = subprocess.run(
        ["git", "write-tree"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if res.returncode != 0 or not res.stdout.strip():
        detalhe = (res.stderr or res.stdout).strip() or f"exit {res.returncode}"
        raise RuntimeError(f"Falha ao obter git write-tree: {detalhe}")
    return res.stdout.strip()


def montar_mensagem_commit(
    *,
    titulo: str,
    identidade: dict[str, str],
    sessao: str,
    tree_sha: str,
    supervisao: str = "assistida",
    corpo: str | None = None,
    coautor: dict[str, str] | None = None,
    ts: str | None = None,
) -> str:
    """Monta mensagem no formato canonico exigido por ``.husky/commit-msg``."""
    carimbo = ts if ts is not None else datetime.now().astimezone().isoformat(timespec="seconds")
    assinatura = (
        f"Assinatura: {identidade['nome']} [Tier {identidade['tier']}] -- "
        f"modelo={identidade['modelo']} "
        f"condutor={identidade['veiculo']} "
        f"ts={carimbo} "
        f"sha={tree_sha} "
        f"supervisao={supervisao} "
        f"sessao={sessao}"
    )
    blocos = [titulo.strip()]
    if corpo and corpo.strip():
        blocos.append(corpo.strip())
    trailers = [assinatura]
    if coautor is not None:
        trailers.append(f"Co-authored-by: {coautor['nome']} <{coautor['email']}>")
    blocos.append("\n".join(trailers))
    return "\n\n".join(blocos) + "\n"


def validar_com_hook_commit_msg(
    msg_texto: str,
    *,
    autor_nome: str,
    autor_email: str,
    repo_root: Path | None = None,
) -> tuple[bool, str]:
    """Executa o ``.husky/commit-msg`` real via ``sh`` em arquivo UTF-8 sem BOM."""
    raiz = repo_root if repo_root is not None else _repo_root()
    hook = raiz / ".husky" / "commit-msg"
    sh = localizar_sh()
    if sh is None:
        return False, "Interpretador POSIX sh/bash nao encontrado."
    if not hook.is_file():
        return False, f"Hook nao encontrado: {hook}"

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".txt", delete=False) as tmp:
            tmp.write(msg_texto)
            tmp_path = Path(tmp.name)
        env = {
            **os.environ,
            "GIT_AUTHOR_NAME": autor_nome,
            "GIT_AUTHOR_EMAIL": autor_email,
            "GIT_COMMITTER_NAME": autor_nome,
            "GIT_COMMITTER_EMAIL": autor_email,
        }
        res = subprocess.run(
            [sh, str(hook), str(tmp_path)],
            cwd=raiz,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        saida = (res.stdout + res.stderr).strip()
        return res.returncode == 0, saida
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)


def _construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Monta e valida mensagem de commit via .husky/commit-msg antes do git commit."
    )
    parser.add_argument("--agente", required=True, help="Nome ou modelo canonico do autor (agent_identities.json).")
    parser.add_argument("--coautor", default=None, help="Nome ou modelo canonico opcional para Co-authored-by.")
    parser.add_argument("--sessao", required=True, help="Identificador da sessao.")
    parser.add_argument(
        "--supervisao",
        choices=("assistida", "automatizada"),
        default="assistida",
        help="Modo de supervisao do commit.",
    )
    grupo_msg = parser.add_mutually_exclusive_group(required=True)
    grupo_msg.add_argument("--titulo", help="Titulo Conventional Commits (<= 100 chars).")
    grupo_msg.add_argument("--msg-arquivo", type=Path, help="Arquivo UTF-8 contendo a mensagem completa.")
    grupo_corpo = parser.add_mutually_exclusive_group()
    grupo_corpo.add_argument("--corpo", default=None, help="Corpo textual opcional da mensagem.")
    grupo_corpo.add_argument("--corpo-arquivo", type=Path, default=None, help="Arquivo UTF-8 com o corpo opcional.")
    parser.add_argument(
        "--executar",
        action="store_true",
        help="Se valido, executa git commit com todos os hooks ativos (sem bypass). Default: dry-run.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Ponto de entrada CLI."""
    parser = _construir_parser()
    args = parser.parse_args(argv)
    raiz = _repo_root()

    try:
        identidade = carregar_identidade(args.agente, raiz / "data" / "agent_identities.json")
        coautor = carregar_identidade(args.coautor, raiz / "data" / "agent_identities.json") if args.coautor else None
    except ValueError as exc:
        print(f"[COMMIT-SOTA ERRO] {exc}", file=sys.stderr)
        return 1

    if args.msg_arquivo is not None:
        if args.corpo is not None or args.corpo_arquivo is not None:
            print(
                "[COMMIT-SOTA ERRO] --msg-arquivo nao pode ser combinado com --corpo/--corpo-arquivo.", file=sys.stderr
            )
            return 1
        msg_texto = args.msg_arquivo.read_text(encoding="utf-8")
    else:
        corpo: str | None = args.corpo
        if args.corpo_arquivo is not None:
            corpo = args.corpo_arquivo.read_text(encoding="utf-8")
        try:
            tree_sha = _obter_tree_sha(raiz)
        except RuntimeError as exc:
            print(f"[COMMIT-SOTA ERRO] {exc}", file=sys.stderr)
            return 1
        msg_texto = montar_mensagem_commit(
            titulo=args.titulo,
            identidade=identidade,
            sessao=args.sessao,
            tree_sha=tree_sha,
            supervisao=args.supervisao,
            corpo=corpo,
            coautor=coautor,
        )

    ok, saida = validar_com_hook_commit_msg(
        msg_texto,
        autor_nome=identidade["nome"],
        autor_email=identidade["email"],
        repo_root=raiz,
    )
    if saida:
        print(saida, file=sys.stdout if ok else sys.stderr)
    if not ok:
        print("[COMMIT-SOTA] Rejeitado pelo .husky/commit-msg (fail-fast; git commit nao executado).", file=sys.stderr)
        return 1

    if not args.executar:
        print("[COMMIT-SOTA OK] Dry-run aprovado pelo .husky/commit-msg.")
        print(msg_texto, end="")
        return 0

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".txt", delete=False) as tmp:
            tmp.write(msg_texto)
            tmp_path = Path(tmp.name)
        env = _garantir_pwsh_no_path(dict(os.environ))
        res = subprocess.run(
            [
                "git",
                "-c",
                f"user.name={identidade['nome']}",
                "-c",
                f"user.email={identidade['email']}",
                "commit",
                "-F",
                str(tmp_path),
            ],
            cwd=raiz,
            env=env,
            check=False,
        )
        return res.returncode
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
