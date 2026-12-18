from algorithms.decode_general import decode_general
from algorithms.decode_abelian import decode_abelian

from utils.timing import benchmark_function

def benchmark_decoders(G, K, idempotents, r, t, repetitions=3):

    results = {
        "group_order": G.order(),
        "field_order": K.order(),
        "t": t
    }

    # General
    general_stats = benchmark_function(
        decode_general,
        G, K, idempotents, r, t,
        repetitions=repetitions
    )

    results["general_time"] = general_stats["avg_time"]
    results["general_memory_MB"] = general_stats["avg_memory_MB"]

    # Abelian
    abelian_stats = benchmark_function(
        decode_abelian,
        G, K, idempotents, r, t,
        repetitions=repetitions
    )

    results["abelian_time"] = abelian_stats["avg_time"]
    results["abelian_memory_MB"] = abelian_stats["avg_memory_MB"]

    return results