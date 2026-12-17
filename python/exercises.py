"""Work here. Run python3 check.py 1 from the repository root to start."""


def lift(f, g):
    """1. Given f:A→B and g:B→A return a function (A→A)→(B→B).
    Use f, h and g once each. Do not assume that f and g are inverses.
    """
    raise NotImplementedError("Start by writing lambda h: lambda b: ...")


def family(fibers):
    """2. Return two lists, (tagged pairs, sections), in input order.
    For [[], ['a','b']] the answer is ([(1,'a'),(1,'b')], []).
    A section is a tuple. What happens if the base itself is empty?
    """
    raise NotImplementedError("Try itertools.product")


def transport(bit, swaps):
    """3. Return (final bit, cost). Each True flips the bit and costs 1.
    False is identity at zero cost. Reject non-bits with ValueError.
    """
    raise NotImplementedError("Which observation survives a second flip?")


def winding(path):
    """4. Input is a string of '+' and '-' steps. Return (integer, parity).
    Start at level 0. Reject an invalid character with KeyError or ValueError.
    """
    raise NotImplementedError("What is the parity of -1?")


def audit(xs, ys):
    """5. Return three Booleans testing the proposed sort output ys.
    (ordered, ordered + same length and support, ordered + same multiset)
    Inputs are lists of integers. Preserve both inputs unchanged.
    """
    raise NotImplementedError("Try collections.Counter")


def completions(pattern):
    """6. Return all binary strings with exactly one 1 matching the pattern.
    '?' leaves a slot open. Return a sorted list, e.g. '0??' gives ['001','010'].
    Reject other characters with ValueError. Allow any pattern length.
    """
    raise NotImplementedError("Try placing the unique 1 in each position")
