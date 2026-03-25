from __future__ import annotations

from fractions import Fraction
from typing import List, Tuple


def fibonacci_pairs(a0: int, b0: int, transitions: int = 11) -> List[Tuple[int, int]]:
    """
    Return the register pairs (A_i, B_i) for an unrolled Fibonacci network.

    Pair i stores (F_i, F_{i+1}) relative to the chosen starting values.
    With (0, 1) and transitions=11, the final pair is (89, 144).
    """
    pairs = [(a0, b0)]
    a, b = a0, b0
    for _ in range(transitions):
        a, b = b, a + b
        pairs.append((a, b))
    return pairs


def fibonacci_reactions(transitions: int = 11) -> List[str]:
    """
    Unrolled abstract CRN for the Fibonacci update
        (A_i, B_i) -> (A_{i+1}, B_{i+1}) = (B_i, A_i + B_i)

    Reactions are intentionally written at the CRN level (not DNA strand level).
    """
    rxns: List[str] = []
    for i in range(transitions):
        rxns.append(f"A{i} -> B{i+1}")
        rxns.append(f"B{i} -> A{i+1} + B{i+1}")
    return rxns


def biquad_cycles(inputs: List[int]):
    """
    Simulate the ideal settled values for the RGB biquad filter in Fig. 2.

    Internal state interpretation:
      s1 = content of the first delay register (B1 at the start of a cycle)
      s2 = content of the second delay register (B2 at the start of a cycle)

    Recurrence:
      F = s1 / 8
      H = s2 / 8
      Xtot = x + F + H
      A = Xtot / 8
      C = F
      E = H
      Y = A + C + E
      new_s1 = Xtot
      new_s2 = s1
    """
    rows = []
    s1 = Fraction(0, 1)
    s2 = Fraction(0, 1)
    for n, x in enumerate(inputs, start=1):
        F = s1 / 8
        H = s2 / 8
        Xtot = Fraction(x, 1) + F + H
        A = Xtot / 8
        C = F
        E = H
        Y = A + C + E
        rows.append(
            {
                "cycle": n,
                "input_x": Fraction(x, 1),
                "B1_start": s1,
                "B2_start": s2,
                "F": F,
                "H": H,
                "X_total": Xtot,
                "A": A,
                "C": C,
                "E": E,
                "Y": Y,
                "B1_end": Xtot,
                "B2_end": s1,
            }
        )
        s2 = s1
        s1 = Xtot
    return rows


def frac_to_str(q: Fraction) -> str:
    if q.denominator == 1:
        return str(q.numerator)
    return f"{q.numerator}/{q.denominator} = {float(q):.10g}"


def main() -> None:
    print("=== Problem 1: Fibonacci ===")
    print("Abstract unrolled CRN:")
    for r in fibonacci_reactions():
        print("  ", r)

    for a0, b0 in [(0, 1), (3, 7)]:
        print(f"\nStart = ({a0}, {b0})")
        pairs = fibonacci_pairs(a0, b0)
        for i, (a, b) in enumerate(pairs):
            print(f"  stage {i:2d}: A{i}={a}, B{i}={b}")
        print(f"  final output taken from B{len(pairs)-1} = {pairs[-1][1]}")

    print("\n=== Problem 2: Biquad, 5 cycles ===")
    rows = biquad_cycles([100, 5, 500, 20, 250])
    for row in rows:
        print(f"\nCycle {row['cycle']}")
        for key in [
            'input_x', 'B1_start', 'B2_start', 'F', 'H', 'X_total',
            'A', 'C', 'E', 'Y', 'B1_end', 'B2_end'
        ]:
            print(f"  {key:10s}: {frac_to_str(row[key])}")


if __name__ == "__main__":
    main()
