"""Exact finite Gram checks and 256-bit enclosures for the open-chain example."""
from fractions import Fraction
from itertools import product

from flint import arb, ctx


def check_grams():
    rows = ((4, 3), (-3, 4))
    for length in range(2, 11):
        gram = [[0] * 4 for _ in range(4)]
        for word in product(range(2), repeat=length):
            amplitude = 1
            for left, right in zip(word, word[1:]):
                amplitude *= rows[left][right]
            column = [0] * 4
            for b in range(2):
                column[2 * word[0] + b] = amplitude * rows[word[-1]][b]
            for i, vi in enumerate(column):
                for j, vj in enumerate(column):
                    gram[i][j] += vi * vj
        g = Fraction(7, 25) ** (length - 1)
        for i, j in product(range(4), repeat=2):
            a, b = divmod(i, 2)
            c, d = divmod(j, 2)
            expected = sum((1 + (-1) ** (a + s) * g) *
                           Fraction(rows[s][b] * rows[s][d], 25)
                           for s in range(2)) if a == c else 0
            assert Fraction(2 * gram[i][j], 25 ** length) == expected
    print("Exact whitened Gram entries verified at lengths 2 through 10.")


def integer(ball):
    value = ball.unique_fmpz()
    assert value is not None, ball
    return int(value)


def show(label, ball):
    enclosure = ball.str(55, radius=True)
    assert arb(enclosure).contains(ball)
    print(f"{label} = {enclosure}")


def certify():
    ctx.prec = 256
    w = 3
    theta, nu = arb(9) / 10, arb(3) / 5
    ratio = arb(7) / 25
    g, rho = ratio ** (w - 1), ratio ** w
    eps = 3 * g / (2 * (1 - g))
    assert eps * arb(2).sqrt() < 1
    gamma = (1 - arb(2).sqrt() * eps) ** 2
    sigma_max = (gamma / 2).sqrt()
    y = (-2 * nu * (1 - theta)).exp()
    base = (1 + (2 * theta * (nu + sigma_max)).exp()) * (1 + y) / (1 - y)
    prefactor = base ** 2 + eps * rho.sqrt() / (1 - rho.sqrt())
    log_b = prefactor.log()
    b0 = max(1, integer((32 * theta ** 2 * gamma / rho.log() ** 2).ceil()))
    branch1 = theta ** 2 * gamma / (16 * arb(2).sqrt() * log_b)
    branch2 = theta / 2 * (gamma / (2 * b0)).sqrt()
    assert branch1 < branch2
    physical_rate = branch1 / (4 * w)
    assert prefactor < 24380 and physical_rate > arb(1) / 5042
    show("B_F", prefactor)
    show("c/(4w)", physical_rate)
    for n, k in ((10**6, 500000), (10**8, integer((10**8 / arb(10**8).log()).floor())),
                 (10**8, 50000000)):
        bound = 24380 * (-arb(k) ** 2 / (5042 * n)).exp()
        assert bound > 0
        show(f"n={n}, k={k}, certified RHS", bound)
    cases = 0
    for cells in (2, 3, 5, 8, 13, 32, 64, 100, 500, 1000, 10000, 100000, 1000000):
        for cutoff in (1, max(1, cells // 2), cells):
            b1 = 32 * log_b ** 2 * cells ** 2 / (theta ** 2 * gamma * cutoff ** 2)
            block = max(b0, integer(b1.ceil()))
            factors = (cells - 2) // block + 1
            mu = theta * (gamma / (2 * block)).sqrt()
            assert factors * log_b - mu * cutoff < log_b - branch1 * cutoff ** 2 / cells
            cases += 1
    print(f"Passed {cases} scalar cutoff checks (including repeated small cutoffs).")


if __name__ == "__main__":
    check_grams()
    certify()
