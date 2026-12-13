"""Exact scalar and finite matrix checks for Proof.md. No floating point."""

if not __debug__:
    raise SystemExit("Run this certificate without -O or -OO.")

from dataclasses import dataclass
from fractions import Fraction as Rat


@dataclass(frozen=True)
class Quad:
    real: Rat
    radical: Rat = Rat(0)

    def __post_init__(self):
        for value in (self.real, self.radical):
            if not isinstance(value, (int, Rat)):
                raise TypeError(value)

    def __add__(self, other):
        other = field(other)
        return Quad(self.real + other.real, self.radical + other.radical)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.real, -self.radical)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        other = field(other)
        return Quad(self.real * other.real + 17 * self.radical * other.radical,
                    self.real * other.radical + self.radical * other.real)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = field(other)
        conjugate = Quad(other.real, -other.radical)
        return self * conjugate * Rat(1, (other * conjugate).real)

    def __rtruediv__(self, other):
        return field(other) / self

    def positive(self):
        if self.radical == 0:
            return self.real > 0
        if self.radical > 0:
            return self.real >= 0 or 17 * self.radical**2 > self.real**2
        return self.real > 0 and self.real**2 > 17 * self.radical**2


def field(value):
    return value if isinstance(value, Quad) else Quad(value)


def check(condition):
    if not condition:
        raise ArithmeticError('certificate failure')


def bernstein(name, quadratic):
    left, middle, right = map(quadratic, (0, Rat(1, 2), 1))
    coefficients = (left, 2 * middle - (left + right) / 2, right)
    check(all(value.positive() for value in coefficients))
    print(name, 'positive Bernstein coefficients:', coefficients)


root = Quad(0, 1)
scale = (1 + root) / 8
square = scale * scale
large = scale + Rat(1, 2)
factor = Rat(29, 25)
check(4 * square == 1 + scale)
check(scale.positive() and (1 - factor * scale).positive())
check((factor**4 * scale - large).positive())
check(square * (1 / large + 1 / scale) == Quad(1))
for endpoint in (Rat(1, 2), 1):
    first = 1 - large + 2 * scale * endpoint
    second = 1 - scale + 2 * scale * (1 - endpoint)
    check(first.positive() and second.positive())
    margin = first * second - square
    check(margin == Quad(0) or margin.positive())
print('Rectangle endpoints, wing factor and saturation: PASS')


def rank_two(corner):
    denominator = 1 - factor * scale + scale * (1 - corner)
    return (2 * scale + square / large * (2 - corner)) * denominator - 4 * square * (1 - corner)


def other_ranks(corner):
    return (1 + 2 * scale * corner - square) * (1 - scale * corner) - 4 * square * corner * (1 - corner)


bernstein('Rank 2', rank_two)
bernstein('Ranks 0,3,4', other_ranks)

half = Rat(1, 2)
matrix = [[0, -half, -half], [-half, 1, -half], [-half, -half, 0]]
lowest = (1 - root) / 4
for eigenvalue in (lowest, (1 + root) / 4, Quad(half)):
    vector = [1, -1 - 2 * eigenvalue, 1] if eigenvalue != Quad(half) else [1, 0, -1]
    for row, entry in zip(matrix, vector):
        check(field(sum(num * val for num, val in zip(row, vector))) == eigenvalue * entry)
check(1 + 2 * scale * lowest == Quad(0))
check(9 / (9 + 8 * scale) == 9 / (10 + root))
print('Matched PT spectrum and sharp noise: PASS')

wing_pairs = ({'02', '20'}, {'12', '21'})
columns = [('20', '21'), ('02', '12')]
rows = []
for left, right in ((0, 1), (1, 0)):
    for pair in wing_pairs:
        rows.append([int(index == selected and label in pair)
                     for labels, selected in zip(columns, (left, right))
                     for index, label in enumerate(labels)])
check(sorted(rows) == sorted([[int(row == col) for col in range(4)] for row in range(4)]))
print('Plane-motion minor is a permutation matrix: PASS')
