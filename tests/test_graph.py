"""Тесты модели графа (этап 3)."""

import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(__file__), "..", "src")
)

from graph import Graph  # noqa: E402

def test_add_edge_creates_nodes():
    """Проверка создания узлов при добавлении ребра."""
    graph = Graph()
    graph.add_edge("A", "B")
    assert set(graph.adjacency.keys()) == {"A", "B"}
    assert graph.children("A") == ["B"]

def test_add_edge_deduplicates():
    """Проверка дедупликации рёбер."""
    graph = Graph()
    graph.add_edge("A", "B")
    graph.add_edge("A", "B")
    assert graph.children("A") == ["B"]
