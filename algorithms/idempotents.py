from sage.all import *

def safe_idempotents(G, K):
    """
    Calcula idempotentes ortogonales centrales
    usando extensión de cuerpo si es necesario.
    """

    if G.order() % K.characteristic() == 0:
        raise ValueError("KG no es semisimple")

    try:
        KG = GroupAlgebra(G, K)
        return list(KG.central_orthogonal_idempotents())

    except Exception:

        # Buscar extensión splitting razonable
        n = lcm([g.order() for g in G])

        q = K.order()

        try:
            m = Mod(q, n).multiplicative_order()
        except:
            m = 1

        if m == 1:
            L = K
        else:
            L = GF(q**m)

        LG = GroupAlgebra(G, L)

        return list(LG.central_orthogonal_idempotents())
