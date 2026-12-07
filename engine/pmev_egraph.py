"""Motor de Saturacao de Igualdade (E-Graph estilo `egg`) para Operadores PMev.

Elimina o problema de *phase-ordering* de reescritas sequenciais comprimindo todas as
formas algebricas equivalentes em um E-Graph com fechamento por congruencia (*congruence
closure*) e extraindo a expressao de menor custo global via programacao dinamica.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from math import isclose, isfinite

from engine.pmev_spec import Provenance

EGRAPH_ENGINE_VERSION = "0.2.0-pmev-v3"
EGRAPH_SOLVER_ID = "pmev-egraph-equality-saturation"

DEFAULT_COST_TABLE: dict[str, int] = {
    "const": 1,
    "var": 1,
    "neg": 2,
    "add": 2,
    "sub": 2,
    "mul": 3,
    "mix": 4,
    "div": 6,
    "pow": 10,
}

EGRAPH_ASSUMPTIONS: tuple[str, ...] = (
    "ieee754-finite-real-field-algebraic-equivalences",
    "additive-cost-model-over-extracted-ast",
    "bounded-egraph-saturation-depth",
)

EGRAPH_LIMITATIONS: tuple[str, ...] = (
    "no-floating-point-rounding-error-modeling",
    "local-cost-table-ignores-vector-register-spilling",
)


@dataclass(frozen=True, slots=True)
class Expr:
    """AST imutavel de expressoes matematicas PMev."""

    op: str
    args: tuple[Expr, ...] = ()
    value: float | str | None = None

    def __repr__(self) -> str:
        if self.op == "const":
            return f"const({self.value!r})"
        if self.op == "var":
            return f"var({self.value!r})"
        args_str = ", ".join(repr(a) for a in self.args)
        return f"{self.op}({args_str})"


def const(v: float) -> Expr:
    """Cria no folha constante finito."""
    fv = float(v)
    if not isfinite(fv):
        raise ValueError("Constant expression value must be finite")
    if isclose(fv, 0.0, abs_tol=0.0):
        fv = 0.0
    return Expr(op="const", args=(), value=fv)


def var(name: str) -> Expr:
    """Cria no folha simbolico (variavel nomeada)."""
    if not name.strip():
        raise ValueError("Variable name must be non-empty")
    return Expr(op="var", args=(), value=name)


def neg(a: Expr) -> Expr:
    return Expr(op="neg", args=(a,))


def add(a: Expr, b: Expr) -> Expr:
    return Expr(op="add", args=(a, b))


def sub(a: Expr, b: Expr) -> Expr:
    return Expr(op="sub", args=(a, b))


def mul(a: Expr, b: Expr) -> Expr:
    return Expr(op="mul", args=(a, b))


def div(a: Expr, b: Expr) -> Expr:
    return Expr(op="div", args=(a, b))


def power(a: Expr, b: Expr) -> Expr:
    return Expr(op="pow", args=(a, b))


def mix(p: Expr, u_term: Expr, v_cont: Expr) -> Expr:
    """Operador Bellman de absorcao: p * u_term + (1 - p) * v_cont."""
    return Expr(op="mix", args=(p, u_term, v_cont))


def expr_cost(expr: Expr, cost_table: Mapping[str, int] | None = None) -> int:
    """Calcula custo computacional aditivo da AST (arvore sintatica)."""
    table = cost_table if cost_table is not None else DEFAULT_COST_TABLE
    base = table.get(expr.op, 1)
    return base + sum(expr_cost(child, table) for child in expr.args)


def _eval_const(expr: Expr) -> float:
    if not isinstance(expr.value, int | float):
        raise ValueError("const node requires numeric value")
    val = float(expr.value)
    if not isfinite(val):
        raise ValueError("Constant value is non-finite")
    return val


def _eval_var(expr: Expr, env: Mapping[str, float]) -> float:
    if not isinstance(expr.value, str) or expr.value not in env:
        raise KeyError(f"Missing variable in evaluation environment: {expr.value!r}")
    val = float(env[expr.value])
    if not isfinite(val):
        raise ValueError(f"Variable {expr.value!r} has non-finite value")
    return val


def _eval_binary(op: str, lhs: float, rhs: float) -> float:
    if op == "add":
        return lhs + rhs
    if op == "sub":
        return lhs - rhs
    if op == "mul":
        return lhs * rhs
    if op == "div":
        if abs(rhs) <= 1e-15:
            raise ZeroDivisionError("Division by zero during AST evaluation")
        return lhs / rhs
    if op == "pow":
        return float(lhs**rhs)
    raise ValueError(f"Unknown expression operator: {op!r}")


def evaluate_expr(expr: Expr, env: Mapping[str, float]) -> float:
    """Avalia numericamente uma AST contra ambiente de variaveis com validacao estrita."""
    if expr.op == "const":
        return _eval_const(expr)
    if expr.op == "var":
        return _eval_var(expr, env)
    if expr.op == "neg":
        return -evaluate_expr(expr.args[0], env)
    if expr.op == "mix":
        p_v = evaluate_expr(expr.args[0], env)
        u_v = evaluate_expr(expr.args[1], env)
        v_v = evaluate_expr(expr.args[2], env)
        res = p_v * u_v + (1.0 - p_v) * v_v
    else:
        lhs = evaluate_expr(expr.args[0], env)
        rhs = evaluate_expr(expr.args[1], env)
        res = _eval_binary(expr.op, lhs, rhs)

    if not isfinite(res):
        raise ValueError(f"Non-finite result evaluating {expr.op!r}")
    return float(res)


@dataclass(frozen=True, slots=True)
class ENode:
    """No canonico dentro de uma e-classe com filhos apontando para IDs de e-classe."""

    op: str
    children: tuple[int, ...] = ()
    value: float | str | None = None


@dataclass(frozen=True, slots=True)
class SaturationStats:
    """Estatisticas da saturacao por congruencia."""

    iterations: int
    saturated: bool
    eclasses: int
    enodes: int


@dataclass(frozen=True, slots=True)
class EGraphOptimizationResult:
    """Resultado completo da otimizacao por E-Graph com prova de equivalencia estrutural."""

    original_expr: Expr
    optimized_expr: Expr
    original_cost: int
    optimized_cost: int
    cost_reduction: int
    eclasses: int
    enodes: int
    iterations: int
    saturated: bool
    provenance: Provenance
    assumptions: tuple[str, ...]
    limitations: tuple[str, ...]


class EGraph:
    """Estrutura Union-Find + Hashcons + Congruence Closure para saturacao de igualdade."""

    def __init__(self) -> None:
        self._parent: list[int] = []
        self._memo: dict[ENode, int] = {}
        self._classes: dict[int, set[ENode]] = {}
        self._parents_of: dict[int, set[tuple[ENode, int]]] = {}
        self._dirty: list[int] = []

    def find(self, cid: int) -> int:
        root = cid
        while self._parent[root] != root:
            root = self._parent[root]
        curr = cid
        while curr != root:
            nxt = self._parent[curr]
            self._parent[curr] = root
            curr = nxt
        return root

    def canonicalize(self, node: ENode) -> ENode:
        if not node.children:
            return node
        return ENode(
            op=node.op,
            children=tuple(self.find(c) for c in node.children),
            value=node.value,
        )

    @property
    def total_enodes(self) -> int:
        return sum(len(nodes) for nodes in self._classes.values())

    @property
    def num_eclasses(self) -> int:
        return len(self._classes)

    def add_enode(self, node: ENode) -> int:
        canon = self.canonicalize(node)
        existing = self._memo.get(canon)
        if existing is not None:
            return self.find(existing)

        cid = len(self._parent)
        self._parent.append(cid)
        self._classes[cid] = {canon}
        self._parents_of[cid] = set()
        self._memo[canon] = cid
        for child in canon.children:
            self._parents_of[child].add((canon, cid))
        return cid

    def add_expr(self, expr: Expr) -> int:
        child_ids = tuple(self.add_expr(arg) for arg in expr.args)
        return self.add_enode(ENode(op=expr.op, children=child_ids, value=expr.value))

    def union(self, a: int, b: int) -> int:
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return ra

        if len(self._classes[ra]) < len(self._classes[rb]):
            ra, rb = rb, ra

        self._parent[rb] = ra
        nodes_b = self._classes.pop(rb)
        self._classes[ra].update(nodes_b)
        parents_b = self._parents_of.pop(rb)
        self._parents_of[ra].update(parents_b)
        self._dirty.append(ra)
        return ra

    def _rebuild_class_nodes(self, root: int) -> None:
        new_nodes: set[ENode] = set()
        for node in tuple(self._classes[root]):
            self._memo.pop(node, None)
            canon = self.canonicalize(node)
            new_nodes.add(canon)
            prev = self._memo.get(canon)
            if prev is not None and self.find(prev) != self.find(root):
                self.union(prev, root)
            self._memo[canon] = self.find(root)
        final_root = self.find(root)
        if final_root in self._classes:
            self._classes[final_root].update(new_nodes)

    def _rebuild_class_parents(self, final_root: int) -> None:
        parents = tuple(self._parents_of.get(final_root, ()))
        new_parents: set[tuple[ENode, int]] = set()
        for p_node, p_cls in parents:
            self._memo.pop(p_node, None)
            c_node = self.canonicalize(p_node)
            c_cls = self.find(p_cls)
            prev = self._memo.get(c_node)
            if prev is not None and self.find(prev) != c_cls:
                c_cls = self.union(prev, c_cls)
            self._memo[c_node] = c_cls
            if c_cls in self._classes:
                self._classes[c_cls].discard(p_node)
                self._classes[c_cls].add(c_node)
            new_parents.add((c_node, c_cls))
        if final_root in self._parents_of:
            self._parents_of[final_root] = new_parents

    def rebuild(self) -> None:
        while self._dirty:
            todo = {self.find(cid) for cid in self._dirty}
            self._dirty.clear()
            for root in todo:
                if root not in self._classes:
                    continue
                self._rebuild_class_nodes(root)
                self._rebuild_class_parents(self.find(root))

    def _const_of(self, cid: int) -> float | None:
        root = self.find(cid)
        for node in self._classes.get(root, ()):
            if node.op == "const" and isinstance(node.value, int | float):
                return float(node.value)
        return None

    def _extract_negated_vars(self, cid: int) -> list[int]:
        neg_root = self.find(cid)
        return [
            self.find(n_node.children[0])
            for n_node in self._classes.get(neg_root, ())
            if n_node.op == "neg" and len(n_node.children) == 1
        ]

    def _matches_one_minus_var(self, cid: int) -> list[int]:
        """Retorna lista de e-classes `p` tais que `cid` representa `1 - p`."""
        matches: list[int] = []
        root = self.find(cid)
        for node in self._classes.get(root, ()):
            if len(node.children) != 2:
                continue
            c0 = self._const_of(node.children[0])
            if c0 is None or abs(c0 - 1.0) > 1e-12:
                continue
            if node.op == "sub":
                matches.append(self.find(node.children[1]))
            elif node.op == "add":
                matches.extend(self._extract_negated_vars(node.children[1]))
        return matches

    def _try_add_node_and_link(
        self,
        target_cid: int,
        new_node: ENode,
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        if self.total_enodes >= max_nodes and self.canonicalize(new_node) not in self._memo:
            return
        cid = self.add_enode(new_node)
        if self.find(cid) != self.find(target_cid):
            unions.append((target_cid, cid))

    def _make_const_and_link(
        self,
        target_cid: int,
        value: float,
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        if not isfinite(value):
            return
        v = 0.0 if isclose(value, 0.0, abs_tol=0.0) else float(value)
        self._try_add_node_and_link(target_cid, ENode(op="const", value=v), max_nodes, unions)

    def _rewrite_neg(
        self,
        root: int,
        ch: tuple[int, ...],
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        x = self.find(ch[0])
        cx = self._const_of(x)
        if cx is not None:
            self._make_const_and_link(root, -cx, max_nodes, unions)
        for inner in tuple(self._classes.get(x, ())):
            if inner.op == "neg" and len(inner.children) == 1:
                unions.append((root, self.find(inner.children[0])))

    def _rewrite_add_associativity(
        self,
        root: int,
        a: int,
        b: int,
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        for left_n in tuple(self._classes.get(a, ())):
            if left_n.op != "add" or len(left_n.children) != 2:
                continue
            if self.total_enodes >= max_nodes:
                break
            x, y = self.find(left_n.children[0]), self.find(left_n.children[1])
            yz = self.add_enode(ENode(op="add", children=(y, b)))
            self._try_add_node_and_link(root, ENode(op="add", children=(x, yz)), max_nodes, unions)

    def _rewrite_add_factoring(
        self,
        root: int,
        a: int,
        b: int,
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        mul_a = [n for n in self._classes.get(a, ()) if n.op == "mul" and len(n.children) == 2]
        mul_b = [n for n in self._classes.get(b, ()) if n.op == "mul" and len(n.children) == 2]
        for ma in mul_a:
            ma0, ma1 = self.find(ma.children[0]), self.find(ma.children[1])
            for mb in mul_b:
                mb0, mb1 = self.find(mb.children[0]), self.find(mb.children[1])
                if ma0 == mb0 and self.total_enodes < max_nodes:
                    rhs = self.add_enode(ENode(op="add", children=(ma1, mb1)))
                    self._try_add_node_and_link(root, ENode(op="mul", children=(ma0, rhs)), max_nodes, unions)
                elif ma1 == mb1 and self.total_enodes < max_nodes:
                    lhs = self.add_enode(ENode(op="add", children=(ma0, mb0)))
                    self._try_add_node_and_link(root, ENode(op="mul", children=(lhs, ma1)), max_nodes, unions)
                self._rewrite_bellman_mix(root, ma0, ma1, mb0, mb1, max_nodes, unions)

    def _rewrite_bellman_mix(
        self,
        root: int,
        ma0: int,
        ma1: int,
        mb0: int,
        mb1: int,
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        if ma0 in self._matches_one_minus_var(mb0):
            self._try_add_node_and_link(root, ENode(op="mix", children=(ma0, ma1, mb1)), max_nodes, unions)
        if ma0 in self._matches_one_minus_var(mb1):
            self._try_add_node_and_link(root, ENode(op="mix", children=(ma0, ma1, mb0)), max_nodes, unions)

    def _rewrite_add(
        self,
        root: int,
        ch: tuple[int, ...],
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        a, b = self.find(ch[0]), self.find(ch[1])
        ca, cb = self._const_of(a), self._const_of(b)
        if ca is not None and cb is not None:
            self._make_const_and_link(root, ca + cb, max_nodes, unions)
        if ca is not None and isclose(ca, 0.0, abs_tol=0.0):
            unions.append((root, b))
        if cb is not None and isclose(cb, 0.0, abs_tol=0.0):
            unions.append((root, a))
        self._try_add_node_and_link(root, ENode(op="add", children=(b, a)), max_nodes, unions)
        self._rewrite_add_associativity(root, a, b, max_nodes, unions)
        self._rewrite_add_factoring(root, a, b, max_nodes, unions)

    def _rewrite_sub(
        self,
        root: int,
        ch: tuple[int, ...],
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        a, b = self.find(ch[0]), self.find(ch[1])
        ca, cb = self._const_of(a), self._const_of(b)
        if ca is not None and cb is not None:
            self._make_const_and_link(root, ca - cb, max_nodes, unions)
        if cb is not None and isclose(cb, 0.0, abs_tol=0.0):
            unions.append((root, a))
        if a == b:
            self._make_const_and_link(root, 0.0, max_nodes, unions)

    def _rewrite_mul(
        self,
        root: int,
        ch: tuple[int, ...],
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        a, b = self.find(ch[0]), self.find(ch[1])
        ca, cb = self._const_of(a), self._const_of(b)
        if ca is not None and cb is not None:
            self._make_const_and_link(root, ca * cb, max_nodes, unions)
        if (ca is not None and isclose(ca, 0.0, abs_tol=0.0)) or (cb is not None and isclose(cb, 0.0, abs_tol=0.0)):
            self._make_const_and_link(root, 0.0, max_nodes, unions)
        if ca is not None and isclose(ca, 1.0, abs_tol=1e-12):
            unions.append((root, b))
        if cb is not None and isclose(cb, 1.0, abs_tol=1e-12):
            unions.append((root, a))
        self._try_add_node_and_link(root, ENode(op="mul", children=(b, a)), max_nodes, unions)

    def _rewrite_div(
        self,
        root: int,
        ch: tuple[int, ...],
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        a, b = self.find(ch[0]), self.find(ch[1])
        ca, cb = self._const_of(a), self._const_of(b)
        if ca is not None and cb is not None and abs(cb) > 1e-15:
            self._make_const_and_link(root, ca / cb, max_nodes, unions)
        if cb is not None and isclose(cb, 1.0, abs_tol=1e-12):
            unions.append((root, a))
        if ca is not None and isclose(ca, 0.0, abs_tol=0.0) and cb is not None and abs(cb) > 1e-15:
            self._make_const_and_link(root, 0.0, max_nodes, unions)

    def _rewrite_pow(
        self,
        root: int,
        ch: tuple[int, ...],
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        a, b = self.find(ch[0]), self.find(ch[1])
        cb = self._const_of(b)
        if cb is None:
            return
        if isclose(cb, 0.0, abs_tol=0.0):
            self._make_const_and_link(root, 1.0, max_nodes, unions)
        elif isclose(cb, 1.0, abs_tol=1e-12):
            unions.append((root, a))
        elif isclose(cb, 2.0, abs_tol=1e-12):
            self._try_add_node_and_link(root, ENode(op="mul", children=(a, a)), max_nodes, unions)

    def _rewrite_mix(
        self,
        root: int,
        ch: tuple[int, ...],
        max_nodes: int,
        unions: list[tuple[int, int]],
    ) -> None:
        p, u, v = self.find(ch[0]), self.find(ch[1]), self.find(ch[2])
        cp, cu, cv = self._const_of(p), self._const_of(u), self._const_of(v)
        if cp is not None and isclose(cp, 0.0, abs_tol=0.0):
            unions.append((root, v))
        elif cp is not None and isclose(cp, 1.0, abs_tol=1e-12):
            unions.append((root, u))
        elif cp is not None and cu is not None and cv is not None:
            self._make_const_and_link(root, cp * cu + (1.0 - cp) * cv, max_nodes, unions)
        if u == v:
            unions.append((root, u))

    def _collect_rewrites(self, max_nodes: int) -> list[tuple[int, int]]:
        unions: list[tuple[int, int]] = []
        handlers = {
            "neg": (1, self._rewrite_neg),
            "add": (2, self._rewrite_add),
            "sub": (2, self._rewrite_sub),
            "mul": (2, self._rewrite_mul),
            "div": (2, self._rewrite_div),
            "pow": (2, self._rewrite_pow),
            "mix": (3, self._rewrite_mix),
        }
        for cls_id in tuple(self._classes):
            root = self.find(cls_id)
            if root not in self._classes:
                continue
            for node in tuple(self._classes[root]):
                spec = handlers.get(node.op)
                if spec is not None and len(node.children) == spec[0]:
                    spec[1](root, node.children, max_nodes, unions)
        return unions

    def saturate(self, max_iters: int = 12, max_nodes: int = 2000) -> SaturationStats:
        """Executa saturacao iterativa por regras algebricas e PMev ate ponto fixo ou limite."""
        if max_iters < 1 or max_nodes < 1:
            raise ValueError("max_iters and max_nodes must be >= 1")

        saturated = False
        iters_run = 0
        for it in range(1, max_iters + 1):
            iters_run = it
            prev_classes = self.num_eclasses
            prev_nodes = self.total_enodes

            unions = self._collect_rewrites(max_nodes=max_nodes)
            changed = False
            for a, b in unions:
                if self.find(a) != self.find(b):
                    self.union(a, b)
                    changed = True
            self.rebuild()

            if not changed and self.num_eclasses == prev_classes and self.total_enodes == prev_nodes:
                saturated = True
                break
            if self.total_enodes >= max_nodes:
                break

        return SaturationStats(
            iterations=iters_run,
            saturated=saturated,
            eclasses=self.num_eclasses,
            enodes=self.total_enodes,
        )

    def _candidate_cost_expr(
        self,
        node: ENode,
        best: dict[int, tuple[int, Expr]],
        table: Mapping[str, int],
    ) -> tuple[int, Expr] | None:
        child_results: list[tuple[int, Expr]] = []
        for child_id in node.children:
            res = best.get(self.find(child_id))
            if res is None:
                return None
            child_results.append(res)
        op_cost = table.get(node.op, 1)
        total_cost = op_cost + sum(c for c, _ in child_results)
        candidate_expr = Expr(
            op=node.op,
            args=tuple(e for _, e in child_results),
            value=node.value,
        )
        return total_cost, candidate_expr

    def _relax_eclasses(
        self,
        best: dict[int, tuple[int, Expr]],
        table: Mapping[str, int],
    ) -> bool:
        changed = False
        for cls_id in tuple(self._classes):
            root = self.find(cls_id)
            for node in self._classes.get(root, ()):
                candidate = self._candidate_cost_expr(node, best, table)
                if candidate is None:
                    continue
                current = best.get(root)
                if (
                    current is None
                    or candidate[0] < current[0]
                    or (candidate[0] == current[0] and repr(candidate[1]) < repr(current[1]))
                ):
                    best[root] = candidate
                    changed = True
        return changed

    def extract_best(
        self,
        root_id: int,
        cost_table: Mapping[str, int] | None = None,
    ) -> tuple[Expr, int]:
        """Extrai a AST de menor custo global via programacao dinamica bottom-up."""
        table = cost_table if cost_table is not None else DEFAULT_COST_TABLE
        best: dict[int, tuple[int, Expr]] = {}

        changed = True
        while changed:
            changed = self._relax_eclasses(best, table)

        target = self.find(root_id)
        found = best.get(target)
        if found is None:
            raise RuntimeError(f"Failed to extract valid AST for e-class {target}")
        cost_val, expr = found
        return expr, cost_val


def optimize_pmev_expr(
    expr: Expr,
    *,
    max_iters: int = 12,
    max_nodes: int = 2000,
    cost_table: Mapping[str, int] | None = None,
) -> EGraphOptimizationResult:
    """Satura e extrai a versao de menor custo computacional de uma expressao PMev."""
    table = cost_table if cost_table is not None else DEFAULT_COST_TABLE
    original_cost = expr_cost(expr, table)

    egraph = EGraph()
    root_id = egraph.add_expr(expr)
    stats = egraph.saturate(max_iters=max_iters, max_nodes=max_nodes)
    optimized_expr, optimized_cost = egraph.extract_best(root_id, table)

    return EGraphOptimizationResult(
        original_expr=expr,
        optimized_expr=optimized_expr,
        original_cost=original_cost,
        optimized_cost=optimized_cost,
        cost_reduction=original_cost - optimized_cost,
        eclasses=stats.eclasses,
        enodes=stats.enodes,
        iterations=stats.iterations,
        saturated=stats.saturated,
        provenance=Provenance(
            engine_version=EGRAPH_ENGINE_VERSION,
            solver_id=EGRAPH_SOLVER_ID,
            iterations=stats.iterations,
        ),
        assumptions=EGRAPH_ASSUMPTIONS,
        limitations=EGRAPH_LIMITATIONS,
    )
