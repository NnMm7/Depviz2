"""Обход графа зависимостей (DFS с рекурсией)."""

from dataclasses import dataclass, field

from graph import Graph

@dataclass
class TraversalResult:
    """Результат обхода."""

    order: list[str] = field(default_factory=list)
    cycles: list[tuple[str, str]] = field(default_factory=list)

@dataclass
class TraversalContext:
    """Состояние обхода: параметры и множества посещённых узлов."""

    graph: Graph
    max_depth: int
    exclude_substring: str | None = None
    visited: set[str] = field(default_factory=set)
    stack: set[str] = field(default_factory=set)
    result: TraversalResult = field(default_factory=TraversalResult)

def traverse_dfs(
    graph: Graph,
    root: str,
    max_depth: int,
    exclude_substring: str | None = None,
) -> TraversalResult:
    """Обходит граф DFS с рекурсией, с учётом глубины и циклов."""
    result = TraversalResult()
    if root not in graph.adjacency:
        return result

    context = TraversalContext(
        graph=graph,
        max_depth=max_depth,
        exclude_substring=exclude_substring,
        result=result,
    )
    _dfs(context, root, 0, parent=None)
    return result

def _is_excluded(name: str, exclude_substring: str | None) -> bool:
    """Проверяет, нужно ли исключить узел."""
    if not exclude_substring:
        return False
    return exclude_substring in name

def _dfs(
    context: TraversalContext,
    name: str,
    depth: int,
    parent: str | None = None,
) -> None:
    """Рекурсивная часть обхода."""
    if _is_excluded(name, context.exclude_substring):
        return
    if depth > context.max_depth:
        return
    if name in context.stack:
        context.result.cycles.append((parent or name, name))
        return
    if name in context.visited:
        return

    context.visited.add(name)
    context.stack.add(name)
    context.result.order.append(name)

    for child in context.graph.children(name):
        _dfs(context, child, depth + 1, parent=name)

    context.stack.discard(name)
