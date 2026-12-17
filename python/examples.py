"""From the project root run python3 -m python.examples."""
from itertools import combinations_with_replacement, product
from .solutions import lift, family, transport, winding, audit, completions


def shortest_failure():
    """Search in increasing length over the binary alphabet, including length 0."""
    for n in range(4):
        for x in product(range(2), repeat=n):
            for y in combinations_with_replacement(range(2), n):
                if audit(x, y) == (True, True, False):
                    return x, y


if __name__ == '__main__':
    print('1 / Add one between a doubling and a halving')
    run = lift(lambda n: n // 2, lambda n: 2 * n)
    print('input 3, output', run(lambda n: n + 1)(3))
    print('2 / Tagged pairs and sections')
    print(family([[], [0, 1]]), 'versus empty base', family([]))
    print('3 / Same bit, different cost')
    print(transport(0, []), transport(0, [True, True]))
    print('4 / Winding and parity')
    for path in ('', '++', '--', '++-'):
        print(repr(path), winding(path))
    print('5 / Shortest binary counterexample')
    print(shortest_failure())
    print('6 / Local and global extensions')
    for pattern in ('00?', '0?0', '?00', '000'):
        print(pattern, completions(pattern))
