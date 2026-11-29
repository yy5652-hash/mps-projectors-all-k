"""256-bit Arb enclosures of the Theorem 3 constants B_*, c_*, C_0 and b*w^2.

Inputs (section 6): delta = 1/2, eps = rho = 1/4, theta = nu = 1/2, fed into the
Theorem 1 formulas; K_0 = 2 exp(2/sqrt 5), a_0 = 2/(3 sqrt 5), C_0 = 1 + log(4 K_0)/a_0,
b = c_*/(16 w^2 C_0).
"""
from flint import arb, ctx


def integer(ball):
    value = ball.unique_fmpz()
    assert value is not None, ball
    return int(value)


def show(label, ball):
    print(f"{label} = {ball.str(30, radius=True)}")


def main():
    ctx.prec = 256
    delta, eps, rho = arb(1) / 2, arb(1) / 4, arb(1) / 4
    theta, nu = arb(1) / 2, arb(1) / 2
    s_star = (delta / 2).sqrt()
    y = (-2 * nu * (1 - theta)).exp()
    b_zero = (1 + (2 * theta * (nu + s_star)).exp()) * (1 + y) / (1 - y)
    b_star = b_zero ** 2 + eps * rho.sqrt() / (1 - rho.sqrt())
    log_b = b_star.log()
    b0 = max(1, integer((32 * theta ** 2 * delta / rho.log() ** 2).ceil()))
    branch1 = theta ** 2 * delta / (16 * arb(2).sqrt() * log_b)
    branch2 = theta / 2 * (delta / (2 * b0)).sqrt()
    c_star = branch1 if branch1 < branch2 else branch2
    assert branch1 < branch2
    # Section 3 requires 8 mu <= |log rho| at b = b0; check it.
    assert 8 * theta * (delta / (2 * b0)).sqrt() <= -rho.log()
    k0 = 2 * (2 / arb(5).sqrt()).exp()
    a0 = 2 / (3 * arb(5).sqrt())
    c0 = 1 + (4 * k0).log() / a0
    b_w2 = c_star / (16 * c0)
    print(f"b0 = {b0}")
    show("B_*", b_star)
    show("c_*", c_star)
    show("C_0", c0)
    show("b*w^2", b_w2)
    assert abs(b_star - arb("230.734")) < arb("0.0005")
    assert abs(c_star - arb("1.01525e-3")) < arb("0.000005e-3")
    assert abs(c0 - arb("10.9747")) < arb("0.00005")
    assert abs(b_w2 - arb("5.782e-6")) < arb("0.0005e-6")
    print("Printed Theorem 3 constants reproduced to the displayed digits.")


if __name__ == "__main__":
    main()
