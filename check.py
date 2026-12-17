"""Check one lab, all labs, or the full reference suite. Only the standard library."""
import argparse
import importlib
import unittest
from itertools import product
from python import checker as c
from python.examples import shortest_failure
from python import solutions as impl


class Workshop(unittest.TestCase):
    def test_1_transform(self):
        t = impl.lift(str, int)
        self.assertEqual(t(lambda n: n + 2)('12'), '14')
        self.assertEqual(t(lambda n: n)('03'), '3')
        self.assertEqual(impl.lift(len, lambda n: 'x' * n)(lambda s: s)(3), 3)

    def test_2_fibers(self):
        self.assertEqual(impl.family([[], [0, 1]]), ([(1, 0), (1, 1)], []))
        self.assertEqual(impl.family([]), ([], [()]))
        self.assertEqual(impl.family([[2], [3, 4]])[1], [(2, 3), (2, 4)])
        pairs, sections = impl.family([range(n) for n in (2, 3, 2, 3)])
        self.assertEqual((len(pairs), len(sections)), (10, 36))

    def test_3_transport(self):
        for x in range(2):
            for flags in product([False, True], repeat=3):
                k = sum(flags)
                self.assertEqual(impl.transport(x, flags), (x ^ (k % 2), k))
        with self.assertRaises(ValueError):
            impl.transport(2, [])

    def test_4_winding(self):
        for path, count in [('', 0), ('++-', 1), ('---', -3), ('--', -2)]:
            self.assertEqual(impl.winding(path), (count, count % 2))
        with self.assertRaises((ValueError, KeyError)):
            impl.winding('x')

    def test_5_sort(self):
        for x, y, expected in [([1], [], (1, 0, 0)),
                               ([0, 0, 1], [0, 1, 1], (1, 1, 0)),
                               ([2, 1], [2, 1], (0, 0, 0)),
                               ([3, 1, 3], [1, 3, 3], (1, 1, 1)),
                               ([], [], (1, 1, 1))]:
            original = x[:], y[:]
            self.assertEqual(impl.audit(x, y), expected)
            self.assertEqual((x, y), original)

    def test_6_extensions(self):
        for n in range(5):
            for row in product('01?', repeat=n):
                legal = [''.join(x) for x in product('01', repeat=n)
                         if x.count('1') == 1 and all(p in ('?', b) for p, b in zip(row, x))]
                self.assertEqual(impl.completions(''.join(row)), legal)
        with self.assertRaises(ValueError):
            impl.completions('0X')


class Extra(unittest.TestCase):
    def test_search(self):
        self.assertEqual(shortest_failure(), ((0, 0, 1), (0, 1, 1)))

    def test_composition(self):
        self.assertEqual(str(c.infer(c.chain)), '(A → B) → (B → C) → A → C')

    def test_transformer(self):
        self.assertEqual(str(c.infer(c.transformer, c.environment)), '(A → A) → B → B')

    def test_scope(self):
        ctx = {'x': 'A'}
        self.assertEqual(c.infer(c.Lam('x', 'B', 'x'), ctx), c.Arrow('B', 'B'))
        self.assertEqual(ctx, {'x': 'A'})

    def test_rejection(self):
        for term in ('z', c.App('f', 'b'), c.App('b', 'b'), c.Lam('x', 0, 'x')):
            with self.assertRaises(TypeError):
                c.infer(term, {**c.environment, 'b': 'B'})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lab', nargs='?', choices=list('123456') + ['all', 'solutions'],
                        default='solutions')
    mode = parser.parse_args().lab
    suite = unittest.TestSuite()
    if mode == 'solutions':
        suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(Extra))
    else:
        impl = importlib.import_module('python.exercises')
    for name in unittest.defaultTestLoader.getTestCaseNames(Workshop):
        if mode in ('all', 'solutions') or name.startswith(f'test_{mode}_'):
            suite.addTest(Workshop(name))
    raise SystemExit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
