from random import sample

from sage import *

def random_codeword(KG, idempotent):

    K = KG.base_ring()

    g_list = list(KG.group())

    coeffs = [
        K.random_element()
        for _ in range(len(g_list))
    ]

    random_elem = sum(
        coeffs[i] * KG(g_list[i])
        for i in range(len(g_list))
    )

    return random_elem * idempotent


def random_error(KG, t):

    K = KG.base_ring()

    g_list = list(KG.group())

    coeffs = [
        K.random_element()
        for _ in range(len(g_list))
    ]

    random_elem = sum(
        coeffs[i] * KG(g_list[i])
        for i in range(len(g_list))
    )

    non_zero_indices = sample(range(len(g_list)), t)
    error = sum(
        coeffs[i] * KG(g_list[i])
        for i in non_zero_indices
    )

    return error

def received_word(codeword, error):
    return codeword + error