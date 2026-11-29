"""Exact checks for the free-path Ising calculation (section 7) and the displayed section 5 example."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def check_path(n, q):
    t = (1 - q) / (1 + q)
    a = (1 - q**2) / (1 + q**2)
    weights = {
        s: q ** sum(x != y for x, y in zip(s, s[1:]))
        for s in product((-1, 1), repeat=n)
    }
    norm = sum(weights.values())
    variance = sum(weight * sum(s)**2 for s, weight in weights.items()) / norm
    energy = F(0)
    for s, weight in weights.items():
        for i in range(n):
            flip = s[:i] + (-s[i],) + s[i+1:]
            transition = weights[flip] / (weight + weights[flip])
            energy += weight * transition * (sum(s) - sum(flip))**2 / (2 * norm)
    assert variance == sum(t**abs(i-j) for i in range(n) for j in range(n))
    assert variance == n * (1+t)/(1-t) - 2*t*(1-t**n)/(1-t)**2
    assert energy == (n-2)*(1-a*t) + 2*(1-t**2)
    assert (1-a*t)*(1-t)/(1+t) == 1-a
    assert energy / variance >= 1-a
    if n*q >= 2:
        assert energy / variance <= 4*(1-a)


if __name__ == '__main__':
    for length in range(3, 10):
        for wall_weight in (F(1, 32), F(1, 4), F(2, 5), F(1, 2)):
            check_path(length, wall_weight)
    # Positive Taylor partial sum is a rational lower bound for exp(x).
    x = F(500000**2, 5042 * 10**6)
    lower = sum(x**j / factorial(j) for j in range(101))
    assert F(24380) / lower < F(714, 10**20)
    print("28 exact path checks and the strict section 5 RHS comparison passed.")
