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


_AGENT_IDENTITIES_FILENAME = "agent_identities.json"


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _identities_path(raiz: Path) -> Path:
    return raiz / "data" / _AGENT_IDENTITIES_FILENAME


def _garantir_pwsh_no_path(env: dict[str, str]) -> dict[str, str]:
    candidatos: list[Path] = []
    local_app_data = env.get("LOCALAPPDATA") or os.environ.get("LOCALAPPDATA")
    if local_app_data:
        candidatos.append(Path(local_app_data) / "Programs" / "PowerShell" / "7")
    for var_pf in ("PROGRAMFILES", "PROGRAMW6432"):
        pf = env.get(var_pf) or os.environ.get(var_pf)
        if pf:
            candidatos.append(Path(pf) / "PowerShell" / "7")

    cur_path = env.get("PATH", "")
    cur_lower = {p.lower() for p in cur_path.split(os.pathsep) if p}
    prefixos: list[str] = []
    for pwsh_dir in candidatos:
        dir_str = str(pwsh_dir)
        if pwsh_dir.is_dir() and dir_str.lower() not in cur_lower:
            prefixos.append(dir_str)
            cur_lower.add(dir_str.lower())
    if not prefixos:
        return env
    novo_path = os.pathsep.join((*prefixos, cur_path)) if cur_path else os.pathsep.join(prefixos)
    return {**env, "PATH": novo_path}


def _env_git_autor(base_env: dict[str, str], *, autor_nome: str, autor_email: str) -> dict[str, str]:
    env = {
        **base_env,
        "GIT_AUTHOR_NAME": autor_nome,
        "GIT_AUTHOR_EMAIL": autor_email,
        "GIT_COMMITTER_NAME": autor_nome,
        "GIT_COMMITTER_EMAIL": autor_email,
    }
    return _garantir_pwsh_no_path(env)


def _tem_mudancas_staged(repo_root: Path) -> bool:
    res = subprocess.run(
        ["git", "diff", "--cached", "--quiet"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if res.returncode == 0:
        return False
    if res.returncode == 1:
        return True
    detalhe = (res.stderr or res.stdout).strip() or f"exit {res.returncode}"
    raise RuntimeError(f"Falha ao verificar stage (git diff --cached --quiet): {detalhe}")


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
    path = catalogo_path if catalogo_path is not None else _identities_path(_repo_root())
    dados = json.loads(path.read_text(encoding="utf-8"))
    alvo = nome_ou_modelo.strip().lower()
    if not alvo:
        raise ValueError("Identidade vazia; informe nome ou modelo canonico.")
    canonicas = dados.get("canonicas", [])
    matches_modelo: list[dict[str, str]] = []
    for item in canonicas:
        nome = str(item.get("nome", ""))
        modelo = str(item.get("modelo", ""))
        registro = {
            "nome": nome,
            "email": str(item.get("email", "")),
            "veiculo": str(item.get("veiculo", "")),
            "modelo": modelo,
            "tier": str(item.get("tier", "")),
        }
        if nome.lower() == alvo:
            return registro
        if modelo.lower() == alvo:
            matches_modelo.append(registro)
    if len(matches_modelo) > 1:
        nomes = ", ".join(m["nome"] for m in matches_modelo)
        raise ValueError(f"Modelo '{nome_ou_modelo}' e ambiguo ({nomes}); informe o nome canonico.")
    if len(matches_modelo) == 1:
        return matches_modelo[0]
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
) -> tuple[bool, str, str]:
    """Executa o ``.husky/commit-msg`` real via ``sh`` em arquivo UTF-8 sem BOM.

    Retorna ``(ok, saida, msg_final)`` preservando eventual ``ts=`` injetado pelo hook.
    """
    raiz = repo_root if repo_root is not None else _repo_root()
    hook = raiz / ".husky" / "commit-msg"
    sh = localizar_sh()
    if sh is None:
        return False, "Interpretador POSIX sh/bash nao encontrado.", msg_texto
    if not hook.is_file():
        return False, f"Hook nao encontrado: {hook}", msg_texto

    tmp_path: Path | None = None
    msg_final = msg_texto
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".txt", delete=False) as tmp:
            tmp.write(msg_texto)
            tmp_path = Path(tmp.name)
        env = _env_git_autor(dict(os.environ), autor_nome=autor_nome, autor_email=autor_email)
        res = subprocess.run(
            [sh, str(hook), str(tmp_path)],
            cwd=raiz,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        msg_final = tmp_path.read_text(encoding="utf-8")
        saida = (res.stdout + res.stderr).strip()
        return res.returncode == 0, saida, msg_final
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)


def _construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Monta e valida mensagem de commit via .husky/commit-msg antes do git commit."
    )
    parser.add_argument("--agente", required=True, help="Nome ou modelo canonico do autor (agent_identities.json).")
    parser.add_argument(
        "--modelo",
        default=None,
        help="Sobrescreve o campo modelo= da Assinatura (ex.: para VirtusOrca).",
    )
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


def _resolve_commit_identities(
    args: argparse.Namespace,
    raiz: Path,
) -> tuple[dict[str, str], dict[str, str] | None]:
    catalogo = _identities_path(raiz)
    identidade = carregar_identidade(args.agente, catalogo)
    coautor = carregar_identidade(args.coautor, catalogo) if args.coautor else None
    if args.modelo is not None and args.modelo.strip():
        identidade = {**identidade, "modelo": args.modelo.strip()}
    return identidade, coautor


def _build_or_load_commit_message(
    args: argparse.Namespace,
    raiz: Path,
    identidade: dict[str, str],
    coautor: dict[str, str] | None,
) -> str:
    if args.msg_arquivo is not None:
        if args.corpo is not None or args.corpo_arquivo is not None or args.coautor is not None:
            raise ValueError("--msg-arquivo nao pode ser combinado com --corpo/--corpo-arquivo/--coautor.")
        return args.msg_arquivo.read_text(encoding="utf-8")

    corpo: str | None = args.corpo_arquivo.read_text(encoding="utf-8") if args.corpo_arquivo is not None else args.corpo
    tree_sha = _obter_tree_sha(raiz)
    return montar_mensagem_commit(
        titulo=args.titulo,
        identidade=identidade,
        sessao=args.sessao,
        tree_sha=tree_sha,
        supervisao=args.supervisao,
        corpo=corpo,
        coautor=coautor,
    )


def _execute_git_commit(raiz: Path, identidade: dict[str, str], msg_final: str) -> int:
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".txt", delete=False) as tmp:
            tmp.write(msg_final)
            tmp_path = Path(tmp.name)
        env = _env_git_autor(dict(os.environ), autor_nome=identidade["nome"], autor_email=identidade["email"])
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


def main(argv: Sequence[str] | None = None) -> int:
    """Ponto de entrada CLI."""
    parser = _construir_parser()
    args = parser.parse_args(argv)
    raiz = _repo_root()

    try:
        identidade, coautor = _resolve_commit_identities(args, raiz)
    except ValueError as exc:
        print(f"[COMMIT-SOTA ERRO] {exc}", file=sys.stderr)
        return 1

    if args.executar:
        try:
            tem_staged = _tem_mudancas_staged(raiz)
        except RuntimeError as exc:
            print(f"[COMMIT-SOTA ERRO] {exc}", file=sys.stderr)
            return 1
        if not tem_staged:
            print(
                "[COMMIT-SOTA ERRO] Nenhuma mudanca em stage; execute 'git add' antes de --executar.",
                file=sys.stderr,
            )
            return 1

    try:
        msg_texto = _build_or_load_commit_message(args, raiz, identidade, coautor)
    except (ValueError, RuntimeError) as exc:
        print(f"[COMMIT-SOTA ERRO] {exc}", file=sys.stderr)
        return 1

    ok, saida, msg_final = validar_com_hook_commit_msg(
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
        print(msg_final, end="")
        return 0

    return _execute_git_commit(raiz, identidade, msg_final)


if __name__ == "__main__":
    raise SystemExit(main())
