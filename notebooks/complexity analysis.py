import time
import tracemalloc
import pandas as pd  # Útil para exportar los datos a CSV y hacer gráficas luego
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

def decode_abelian(G, K, idempotents_code, r, t):
    """
    G: grupo finito abeliano
    K: campo finito
    idempotents_code: idempotentes complementarios en KG
    r: elemento de KG a decodificar
    t: capacidad de corrección
    """
    from itertools import combinations
    
    # Verificar semisimplicidad
    if K.characteristic() != 0 and G.order() % K.characteristic() == 0:
        raise ValueError("KG no es semisimple")
    
    # Obtener extensión si es necesaria
    n = G.order()
    q = K.order()
    m = Mod(q, n).multiplicative_order()
    
    if m == 1:
        working_field = K
    else:
        working_field = GF(q**m)
    
    WG = GroupAlgebra(G, working_field)
    g_list = list(G)
    
    # Reconstruir r en WG si es necesario
    if working_field != K:
        r_coeffs = [K(r.coefficient(g)) for g in g_list]
        r_W = sum(working_field(r_coeffs[i]) * WG(g_list[i]) 
                  for i in range(n))
        idempotents_W = WG.central_orthogonal_idempotents()
        # Tomar los idempotentes correspondientes al complemento
        # (misma cantidad que idempotents_code)
        m_code = len(idempotents_code)
        idempotents_W_code = list(idempotents_W[:m_code])
    else:
        r_W = r
        idempotents_W_code = idempotents_code
        WG = GroupAlgebra(G, K)
    
    # Paso 1: síndromes — aquí cada S_h es escalar * e_h
    syndromes = [r_W * e for e in idempotents_W_code]
    
    if all(s == WG.zero() for s in syndromes):
        return r, GroupAlgebra(G, K).zero()
    
    # Extraer escalares mu^h
    mu = []
    for h, s in enumerate(syndromes):
        e_h = idempotents_W_code[h]
        # s = mu^h * e_h, extraer mu^h
        mu_h = None
        for g in g_list:
            e_coeff = e_h.coefficient(g)
            if e_coeff != 0:
                mu_h = s.coefficient(g) / e_coeff
                break
        if mu_h is None:
            raise ValueError(f"No se pudo extraer escalar para idempotente {h}")
        mu.append(mu_h)
    
    # Paso 2: buscar t-subconjunto usando matriz m x t
    for subset in combinations(g_list, t):
        # Construir matriz A de escalares lambda
        A_cols = []
        for gi in subset:
            col = []
            for e_h in idempotents_W_code:
                prod = WG(gi) * e_h
                # prod = lambda * e_h, extraer lambda
                lam = None
                for g in g_list:
                    e_coeff = e_h.coefficient(g)
                    if e_coeff != 0:
                        lam = prod.coefficient(g) / e_coeff
                        break
                if lam is None:
                    raise ValueError(f"No se pudo extraer escalar para {gi}")
                col.append(lam)
            A_cols.append(col)
        
        A_matrix = matrix(working_field, A_cols).transpose()
        mu_vec = vector(working_field, mu)
        
        try:
            solution = A_matrix.solve_right(mu_vec)
            KG = GroupAlgebra(G, K)
            e = sum(K(solution[i]) * KG(subset[i]) for i in range(t))
            return r - e, e
        except ValueError:
            continue
    
    raise ValueError("No se pudo decodificar: errores > t")

def evaluar_rendimiento(G, K, idempotents_code, r, t, num_repeticiones=3):
    """
    Ejecuta ambos algoritmos y mide el tiempo y la memoria.
    Se promedian las repeticiones para mayor precisión.
    """
    resultados = {
        'orden_G': G.order(),
        'q_campo': K.order(),
        't': t,
        'tiempo_general': 0.0,
        'memoria_general_MB': 0.0,
        'tiempo_abeliano': 0.0,
        'memoria_abeliana_MB': 0.0
    }
    
    # --- PRUEBA ALGORITMO GENERAL ---
    tiempos = []
    memoria_pico = []
    for _ in range(num_repeticiones):
        tracemalloc.start()
        inicio = time.perf_counter()
        
        c_gen, e_gen = decode_general(G, K, idempotents_code, r, t)
        
        fin = time.perf_counter()
        _, pico = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        tiempos.append(fin - inicio)
        memoria_pico.append(pico / (1024 * 1024)) # Convertir a Megabytes

    resultados['tiempo_general'] = sum(tiempos) / num_repeticiones
    resultados['memoria_general_MB'] = sum(memoria_pico) / num_repeticiones

    # --- PRUEBA ALGORITMO ABELIANO ---
    tiempos = []
    memoria_pico = []
    for _ in range(num_repeticiones):
        tracemalloc.start()
        inicio = time.perf_counter()
        
        c_ab, e_ab = decode_abelian(G, K, idempotents_code, r, t)
        
        fin = time.perf_counter()
        _, pico = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        tiempos.append(fin - inicio)
        memoria_pico.append(pico / (1024 * 1024))

    resultados['tiempo_abeliano'] = sum(tiempos) / num_repeticiones
    resultados['memoria_abeliana_MB'] = sum(memoria_pico) / num_repeticiones

    return resultados

# Ejemplo de cómo recolectar datos para varios escenarios
data_frames = []

# Experimento A: G y K fijos, variando t
for t in [1, 2, 3, 4, 5]:
    G = CyclicPermutationGroup(4)  # Grupo cíclico de orden 4
    K = GF(5)  # Campo finito de orden 5
    all_idempotents = GroupAlgebra(G, K).central_orthogonal_idempotents()
    # Usar los idempotentes disponibles (ajustar si es necesario)
    idempotentes = all_idempotents[:min(2, len(all_idempotents))]
    r_con_error = GroupAlgebra(G, K).random_element()  # Simular un elemento con error
    
    try:
        res = evaluar_rendimiento(G, K, idempotentes, r_con_error, t)
        data_frames.append(res)
    except Exception as ex:
        print(f"Error en Experimento A (t={t}): {ex}")

# Experimento B: t y K fijos, variando G
test_groups = [
    (CyclicPermutationGroup(4), "C4"),
   (AbelianGroup([2,2]), "C2xC2"),
    (DihedralGroup(4), "D4")
]

for G, name in test_groups:
    K = GF(5)
    all_idempotents = GroupAlgebra(G, K).central_orthogonal_idempotents()
    idempotentes = all_idempotents[:min(2, len(all_idempotents))]
    r_con_error = GroupAlgebra(G, K).random_element()
    t = 2
    
    try:
        res = evaluar_rendimiento(G, K, idempotentes, r_con_error, t)
        res['grupo'] = name
        data_frames.append(res)
    except Exception as ex:
        print(f"Error en Experimento B ({name}): {ex}")

# Experimento C: t y G fijos, variando K
for K in [GF(5), GF(7), GF(11)]:
    G = CyclicPermutationGroup(4)
    all_idempotents = GroupAlgebra(G, K).central_orthogonal_idempotents()
    idempotentes = all_idempotents[:min(2, len(all_idempotents))]
    r_con_error = GroupAlgebra(G, K).random_element()
    t = 2
    
    try:
        res = evaluar_rendimiento(G, K, idempotentes, r_con_error, t)
        res['campo'] = K.order()
        data_frames.append(res)
    except Exception as ex:
        print(f"Error en Experimento C (K=GF({K.order()})): {ex}")

# Exportar resultados a CSV
if data_frames:
    df = pd.DataFrame(data_frames)
    df.to_csv('resultados_decodificacion.csv', index=False)
    print("\nResultados guardados en 'resultados_decodificacion.csv'")
    print(df)
else:
    print("No se recolectaron datos.")
