"""Genera ejemplos numéricos exactos (pequeños y grandes) para la monografía en divulgador/."""
from __future__ import annotations

import sympy
from carmichaellab import FactoredInt, euler_totient, is_probable_prime, totient_preimages


def sec1_totients_and_nontotients() -> None:
    print("=== 1. PREIMAGENES A(k) PARA k PARES <= 36 ===")
    for k in [1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 30, 32, 34, 36]:
        pre = totient_preimages(k)
        print(f"k={k:2d} | A(k)={len(pre):2d} | pre={pre}")
    nontot = [k for k in range(2, 102, 2) if len(totient_preimages(k)) == 0]
    print("Nontotientes pares <= 100:", nontot)


def sec2_large_totient_preserving_examples() -> None:
    print("\n=== 2. EJEMPLOS GRANDES DE TRANSFORMACIONES QUE PRESERVAN phi ===")
    # Ejemplo 1: 1806^2 -> 13/18 * 1806^2
    n1 = 1806**2
    m1 = (13 * n1) // 18
    print(f"1806^2: n={n1}, m={m1}, phi(n)={euler_totient(n1)}, phi(m)={euler_totient(m1)}, eq={euler_totient(n1)==euler_totient(m1)}")

    # Ejemplo 2: Escala grande (decenas de digitos) usando FactoredInt con intercambio mixto 3^2 * 2 -> 13 * 2^0?
    # Tomamos n = 2^50 * 3^2 * 7^2 * 43^2 * 1000003^2 y m = 2^49 * 7^2 * 43^2 * 13 * 1000003^2
    # Verificar: phi(2^50 * 3^2) = 2^49 * 6 = 2^50 * 3; phi(2^49 * 13) = 2^48 * 12 = 2^50 * 3!
    f_n = FactoredInt.from_dict({2: 50, 3: 2, 7: 2, 43: 2, 1000003: 2})
    f_m = FactoredInt.from_dict({2: 49, 7: 2, 43: 2, 13: 1, 1000003: 2})
    print(f"Grande 1: log10(n)={f_n.log10_approx():.2f}, same_totient={f_n.same_totient(f_m)}")
    print(f"  n = {f_n.to_int()}")
    print(f"  m = {f_m.to_int()}")
    print(f"  phi = {f_n.totient_factored().to_int()}")

    # Ejemplo 3: Intercambio con dos primos nuevos sobre un entero astronomico (10^100000+)
    # phi(2^100000 * 3^2 * 5^2) = 2^99999 * (2*3) * (4*5) = 2^100002 * 3 * 5
    # Reemplazamos 3^2 * 5^2 (totiente 120 = 2^3 * 3 * 5) por 11 * 13 (totiente 10 * 12 = 120)!
    # Con 2^100000 presente, gcd(11*13, 2^100000) = 1 -> mismo totiente!
    g_n = FactoredInt.from_dict({2: 100000, 3: 2, 5: 2, 7: 50000})
    g_m = FactoredInt.from_dict({2: 100000, 11: 1, 13: 1, 7: 50000})
    print(f"Astronomico (2 altas {11,13} por 2 bajas {3,5}): log10(n)={g_n.log10_approx():.1f}, same_totient={g_n.same_totient(g_m)}")


def sec3_hyp001_concrete_examples() -> None:
    print("\n=== 3. EJEMPLOS DETALLADOS DE HYP-001 (r - 1 | phi(P_<r^2)) ===")
    primes = list(sympy.primerange(2, 200))
    for r in [5, 7, 11, 13, 19, 29, 37, 53, 73, 101, 109, 181, 197]:
        below = [l for l in primes if l < r]
        fac_r1 = dict(sympy.factorint(r - 1))
        details = []
        for q, e in sorted(fac_r1.items()):
            # count sum_{l < r} v_q(l-1)
            contrib_primes = [l for l in below if (l - 1) % q == 0]
            avail = 1 + sum(sympy.multiplicity(q, l - 1) for l in contrib_primes)
            details.append(f"{q}^{e} (avail={avail}, ej={contrib_primes[:3]})")
        print(f"r={r:3d} | r-1={r-1:3d} = {fac_r1} | " + "; ".join(details))


def sec4_prime_chains_examples() -> None:
    print("\n=== 4. CADENAS DE PRIMOS REALES DESDE d = r^e >= Q ===")
    # Para Q = 9 (d=9, 16, 25) y Q = 25 (d=25, 27, 32, 49)
    for d in [9, 16, 25, 49, 121]:
        # find chains p0 = 1 + d*j, p1 = 1 + p0*k1, p2 = 1 + p1*k2
        found = []
        for j in range(1, 20):
            p0 = 1 + d * j
            if not is_probable_prime(p0):
                continue
            for k1 in range(2, 16, 2):
                p1 = 1 + p0 * k1
                if not is_probable_prime(p1):
                    continue
                for k2 in range(2, 16, 2):
                    p2 = 1 + p1 * k2
                    if is_probable_prime(p2):
                        found.append((d, p0, p1, p2))
                        break
                if len(found) >= 2:
                    break
            if len(found) >= 2:
                break
        for ch in found:
            print(f"  d={ch[0]:3d} -> {ch[1]} -> {ch[2]} -> {ch[3]}")


def sec5_lem027_extended(Q_limit: int = 200_000) -> None:
    print(f"\n=== 5. CERTIFICADO CORTO LEM-027 EXTENDIDO HASTA Q <= {Q_limit} ===")
    pairs = []
    for q in sympy.primerange(3, int(Q_limit**0.5) + 1):
        a = 2
        while q**a <= Q_limit:
            pairs.append((q, a, q**a))
            a += 1
    passed = 0
    failed = 0
    large_samples = []
    for q, a, Q in sorted(pairs, key=lambda t: t[2]):
        X_star = q ** (a - 1) - 1
        needed = a - 1
        count = 0
        first_p = []
        # For very large X_star, stop counting once we exceed needed + 500 or count all if <= 5000
        if X_star <= 5000:
            for k in range(2, X_star + 1, 2):
                p = 1 + q * k
                if is_probable_prime(p):
                    count += 1
                    if len(first_p) < 3:
                        first_p.append(p)
        else:
            for k in range(2, X_star + 1, 2):
                p = 1 + q * k
                if is_probable_prime(p):
                    count += 1
                    if len(first_p) < 3:
                        first_p.append(p)
                    if count >= needed + 500:
                        break
        if count >= needed:
            passed += 1
        else:
            failed += 1
        if (q, a) in {(3, 11), (5, 7), (7, 6), (11, 5), (307, 2), (443, 2)}:
            large_samples.append((q, a, Q, X_star, needed, count, first_p))
    print(f"Total pares Q <= {Q_limit}: {len(pairs)} | Certificados: {passed}/{len(pairs)} | Fallos: {failed}")
    for row in large_samples:
        print(f"  q={row[0]}, a={row[1]}, Q={row[2]}, X*={row[3]}, needed={row[4]}, found>={row[5]}, first={row[6]}")


if __name__ == "__main__":
    sec1_totients_and_nontotients()
    sec2_large_totient_preserving_examples()
    sec3_hyp001_concrete_examples()
    sec4_prime_chains_examples()
    sec5_lem027_extended(200_000)
