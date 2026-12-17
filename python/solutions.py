"""Reference implementations. Use ordinary functions and immutable tuples."""
from collections import Counter
from itertools import product


def lift(f, g):
    """Lab 1. Transform an endomorphism on A into one on B."""
    return lambda h: lambda b: f(h(g(b)))


def family(fibers):
    """Lab 2. Elements are tagged with the input. Sections choose in order."""
    pairs = [(i, value) for i, fiber in enumerate(fibers) for value in fiber]
    return pairs, list(product(*fibers))


def transport(bit, swaps):
    """Lab 3. Apply each swap or identity in order, recording cost."""
    if bit not in (0, 1):
        raise ValueError("expected a bit")
    cost = 0
    for swap in swaps:
        if swap:
            bit = 1 - bit
            cost += 1
    return bit, cost


def winding(path):
    """Lab 4. Model powers of the circle generator and its inverse."""
    step = {'+': 1, '-': -1}
    n = sum(step[c] for c in path)
    return n, n % 2


def audit(xs, ys):
    """Lab 5. Compare weak, support-preserving and multiset contracts."""
    ordered = all(a <= b for a, b in zip(ys, ys[1:]))
    support = ordered and len(xs) == len(ys) and set(xs) == set(ys)
    return ordered, support, ordered and Counter(xs) == Counter(ys)


def completions(pattern):
    """Lab 6. A question mark is a free position. Return strings in lexical order."""
    if any(c not in '01?' for c in pattern):
        raise ValueError("expected 0, 1 or ?")
    answers = []
    for i in reversed(range(len(pattern))):
        candidate = '0' * i + '1' + '0' * (len(pattern) - i - 1)
        if all(p == '?' or p == c for p, c in zip(pattern, candidate)):
            answers.append(candidate)
    return answers
