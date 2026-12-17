"""A small type checker for the simply typed lambda calculus, pp. 4–8 and 11.

A type is a name or an Arrow. Terms are variable names, annotated lambdas
and applications. This fragment has no definitional equality beyond literal
type equality, no effects, no recursion and no dependent or higher types.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Arrow:
    domain: object
    codomain: object

    def __str__(self):
        left = f'({self.domain})' if isinstance(self.domain, Arrow) else self.domain
        return f'{left} → {self.codomain}'


@dataclass(frozen=True)
class Lam:
    variable: str
    annotation: object
    body: object


@dataclass(frozen=True)
class App:
    function: object
    argument: object


def valid_type(t):
    if isinstance(t, str):
        return bool(t)
    return isinstance(t, Arrow) and valid_type(t.domain) and valid_type(t.codomain)


def infer(term, context=None):
    """Γ ⊢ t : A. Return A, or raise TypeError for a failed premise."""
    ctx = {} if context is None else context
    if isinstance(term, str):
        if term not in ctx:
            raise TypeError(f'free variable {term}')
        if not valid_type(ctx[term]):
            raise TypeError(f'invalid type for {term}')
        return ctx[term]
    if isinstance(term, Lam):
        if not isinstance(term.variable, str) or not valid_type(term.annotation):
            raise TypeError('invalid binder')
        local = dict(ctx)
        local[term.variable] = term.annotation
        return Arrow(term.annotation, infer(term.body, local))
    if isinstance(term, App):
        head = infer(term.function, ctx)
        if not isinstance(head, Arrow):
            raise TypeError(f'{head} is not a function type')
        actual = infer(term.argument, ctx)
        if actual != head.domain:
            raise TypeError(f'expected {head.domain}, got {actual}')
        return head.codomain
    raise TypeError('unknown term')


A, B, C = 'A', 'B', 'C'
chain = Lam('f', Arrow(A, B), Lam('g', Arrow(B, C),
            Lam('a', A, App('g', App('f', 'a')))))
transformer = Lam('h', Arrow(A, A),
                  Lam('b', B, App('f', App('h', App('g', 'b')))))
environment = {'f': Arrow(A, B), 'g': Arrow(B, A)}

if __name__ == '__main__':
    print('Composition, p. 11     ', infer(chain))
    print('Transformer, p. 38     ', infer(transformer, environment))
    try:
        infer(App('f', 'b'), {**environment, 'b': B})
    except TypeError as error:
        print('Rejected f(b)          ', error)
