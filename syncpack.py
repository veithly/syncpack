"""Select a maximum self-synchronizing code from a finite alphabetic vocabulary."""
from __future__ import annotations

from collections.abc import Iterable


def _validate(words: Iterable[str], distance: int) -> tuple[str, ...]:
    if type(distance) is not int or distance < 0:
        raise ValueError("distance must be a nonnegative integer")
    ws = tuple(words)
    if any(not isinstance(w, str) or not w or len(w) != len(ws[0]) for w in ws):
        raise ValueError("expected nonempty strings of one common width")
    return ws


def _overlap(x: str, y: str) -> bool:
    return any(x[-i:] == y[:i] for i in range(1, len(x)))


def _compatible(x: str, y: str, distance: int) -> bool:
    return (not _overlap(x, y) and not _overlap(y, x)
            and sum(a != b for a, b in zip(x, y)) >= distance)


def valid(words: Iterable[str], distance: int = 1) -> bool:
    """Check uniqueness, directed proper overlaps including self, and distance."""
    ws = _validate(words, distance)
    return (len(ws) == len(set(ws))
            and all(not _overlap(w, w) for w in ws)
            and all(_compatible(w, v, distance)
                    for i, w in enumerate(ws) for v in ws[:i]))


def maximum(words: Iterable[str], distance: int = 1) -> tuple[str, ...]:
    """Return one maximum-cardinality code. Exponential worst-case time."""
    candidates = set(_validate(words, distance))
    ws = sorted(w for w in candidates if not _overlap(w, w))
    graph = [0] * len(ws)
    for i, w in enumerate(ws):
        for j in range(i):
            if _compatible(w, ws[j], distance):
                graph[i] |= 1 << j
                graph[j] |= 1 << i

    def colored_order(remaining: int) -> list[tuple[int, int]]:
        order = []
        color = 0
        while remaining:
            color += 1
            possible = remaining
            while possible:
                unit = possible & -possible
                v = unit.bit_length() - 1
                order.append((v, color))
                remaining ^= unit
                # This color class must contain no edge.
                possible &= remaining & ~graph[v]
        return order

    best: tuple[int, ...] = ()

    def visit(prefix: tuple[int, ...], remaining: int) -> None:
        nonlocal best
        if len(prefix) > len(best):
            best = prefix
        for v, upper in reversed(colored_order(remaining)):
            # Remaining vertices now use at most upper colors.
            if len(prefix) + upper <= len(best):
                return
            visit(prefix + (v,), remaining & graph[v])
            remaining ^= 1 << v

    visit((), (1 << len(ws)) - 1)
    return tuple(ws[v] for v in sorted(best))
