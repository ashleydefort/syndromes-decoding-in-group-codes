from sage.all import *

from algorithms.idempotents import safe_idempotents
from experiments.benchmarks import benchmark_decoders

from utils.error_generation import random_codeword, random_error, received_word


def run_experiment_C():

    results = []

    G = CyclicPermutationGroup(32)

    t = 2

    for p in [5, 17, 31, 61]:

        try:

            K = GF(p)

            if K.characteristic() != 0 and G.order() % K.characteristic() == 0:

                print(f"[SKIP] p={p} -> KG no semisimple")

                continue

            KG = GroupAlgebra(G, K)

            all_idempotents = safe_idempotents(G, K)

            if len(all_idempotents) < 2:

                print(f"[SKIP] p={p} -> pocos idempotentes")

                continue

            idempotents_code = all_idempotents[:2]

            generator_idempotent = all_idempotents[0]

            c = random_codeword(KG, generator_idempotent)

            e_true = random_error(KG, t=t)

            r = received_word(c, e_true)

            res = benchmark_decoders(G, K, idempotents_code, r, t, repetitions=30)


            n = G.order()
            q = K.order()
            m = Mod(q, n).multiplicative_order()

            res["experiment"] = "C"
            res["group_order"] = n
            res["field_order"] = q
            res["extension_degree"] = m

            results.append(res)

            print(f"[OK] Experiment C - p={p}")

        except Exception as ex:

            print(f"[ERROR] Experiment C - p={p}: {ex}")

    return results
