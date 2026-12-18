from sage.all import *
from algorithms.idempotents import safe_idempotents
from experiments.benchmarks import benchmark_decoders
from utils.error_generation import random_codeword, random_error, received_word


def run_experiment_B():
    results = []

    t = 2
    K = GF(17)

    for n in [16, 32, 64, 128, 256]:

        G = CyclicPermutationGroup(n)

        try:

            if G.order() % K.characteristic() == 0:

                print(f"[SKIP] n={n} -> KG no semisimple")

                continue

            KG = GroupAlgebra(G, K)

            all_idempotents = safe_idempotents(G, K)

            if len(all_idempotents) < 2:

                print(f"[SKIP] n={n} -> pocos idempotentes")

                continue

            idempotents_code = all_idempotents[:2]

            generator_idempotent = all_idempotents[0]

            c = random_codeword(KG, generator_idempotent)

            e_true = random_error(KG, t=t)

            r = received_word(c, e_true)

            res = benchmark_decoders(G, K, idempotents_code, r, t, repetitions=30)

            res["experiment"] = "B"
            res["group_order"] = G.order()

            results.append(res)

            print(f"[OK] Experiment B - n={n}")

        except Exception as ex:

            print(f"[ERROR] Experiment B - n={n}: {ex}")

    return results
