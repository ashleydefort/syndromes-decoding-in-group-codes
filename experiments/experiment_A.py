from sage.all import *
from algorithms.idempotents import safe_idempotents
from experiments.benchmarks import benchmark_decoders
from utils.error_generation import random_codeword, random_error, received_word


def run_experiment_A():

  results = []

  G = CyclicPermutationGroup(32)
  K = GF(17)

  KG = GroupAlgebra(G, K)
  all_idempotents = safe_idempotents(G, K)

  idempotents_code = all_idempotents[: min(2, len(all_idempotents))]

  generator_idempotent = all_idempotents[-1]

  for t in [1, 2, 3, 4, 5]:

      try:

          c = random_codeword(KG, generator_idempotent)

          e_true = random_error(KG, t=t)

          r = received_word(c, e_true)

          res = benchmark_decoders(G, K, idempotents_code, r, t, repetitions=30)

          res["experiment"] = "A"

          results.append(res)

          print(f"[OK] Experiment A - t={t}")

      except Exception as ex:

          print(f"[ERROR] Experiment A - t={t}: {ex}")

  return results
