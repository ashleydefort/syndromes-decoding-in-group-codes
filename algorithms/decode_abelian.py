from sage.all import *
from itertools import combinations


def decode_abelian(G, K, idempotents_code, r, t):

    if K.characteristic() != 0 and G.order() % K.characteristic() == 0:
        raise ValueError("KG no es semisimple")

    n = G.order()
    q = K.order()

    m = Mod(q, n).multiplicative_order()

    if m == 1:
        working_field = K
    else:
        working_field = GF(q**m)

    WG = GroupAlgebra(G, working_field)

    g_list = list(G)

    if working_field != K:

        r_W = sum(
            working_field(r.coefficient(g)) * WG(g)
            for g in g_list
        )

        idempotents_W_code = []

        for e in idempotents_code:

            lifted = sum(
                working_field(e.coefficient(g)) * WG(g)
                for g in g_list
            )

            idempotents_W_code.append(lifted)
    else:

        r_W = r
        idempotents_W_code = idempotents_code

    syndromes = [r_W * e for e in idempotents_W_code]

    if all(s == WG.zero() for s in syndromes):
        return r_W, WG.zero()

    mu = []

    for h, s in enumerate(syndromes):

        e_h = idempotents_W_code[h]

        found = False

        for g in g_list:

            e_coeff = e_h.coefficient(g)

            if e_coeff != 0:

                mu_h = s.coefficient(g) / e_coeff

                mu.append(mu_h)

                found = True

                break

        if not found:
            raise ValueError("No se pudo extraer escalar síndrome")

    for subset in combinations(g_list, t):

        A_cols = []

        for gi in subset:

            col = []

            for e_h in idempotents_W_code:

                found = False

                prod = WG(gi) * e_h

                for g in g_list:

                    e_coeff = e_h.coefficient(g)

                    if e_coeff != 0:

                        lam = prod.coefficient(g) / e_coeff

                        col.append(lam)

                        found = True

                        break

                if not found:
                    raise ValueError("No se pudo extraer lambda")

            A_cols.append(col)

        A_matrix = matrix(working_field, A_cols).transpose()

        mu_vec = vector(working_field, mu)

        try:

            solution = A_matrix.solve_right(mu_vec)

            e = sum(
                solution[i] * WG(subset[i])
                for i in range(t)
            )

            return r_W - e, e

        except ValueError:

            continue

    raise ValueError("No se pudo decodificar: errores > t")