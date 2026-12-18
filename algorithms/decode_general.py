from sage.all import *
from itertools import combinations
def decode_general(G, K, idempotents_code, r, t):
    """
    G: grupo finito
    K: campo finito  
    idempotents_code: lista de idempotentes complementarios
    r: elemento de KG a decodificar
    t: capacidad de corrección
    """
    KG = GroupAlgebra(G, K)
    g_list = list(G)
    n = G.order()
    
    # Verificar semisimplicidad
    if K.characteristic() != 0 and G.order() % K.characteristic() == 0:
        raise ValueError("KG no es semisimple")
    
    # Paso 1: calcular síndromes
    syndromes = [r * e for e in idempotents_code]
    
    # Si todos son cero, no hay error
    if all(s == KG.zero() for s in syndromes):
        return r, KG.zero()
    
    # Paso 2: buscar t-subconjunto
    for subset in combinations(g_list, t):
    # Construir matriz de coeficientes C
      columns = []
      for gi in subset:
          col = []
          for e in idempotents_code:
              prod = KG(gi) * e
              coeffs = [prod.coefficient(g_list[i]) for i in range(n)]
              col.extend(coeffs)
          columns.append(col)
      
      # Construir vector S
      S_vec = []
      for s in syndromes:
          coeffs = [s.coefficient(g_list[i]) for i in range(n)]
          S_vec.extend(coeffs)
      
      # Verificar rango
      C_matrix = matrix(K, columns).transpose()
      S_vector = vector(K, S_vec)
      
      try:
          solution = C_matrix.solve_right(S_vector)
          # Encontró solución — calcular error y palabra
          e = sum(solution[i] * KG(subset[i]) for i in range(t))
          c = r - e
          return c, e
      except ValueError:
          continue
    raise ValueError("No se encontró un subconjunto adecuado para corregir el error")
    
