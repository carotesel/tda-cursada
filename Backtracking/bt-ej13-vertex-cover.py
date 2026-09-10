def arista_sin_cubrir(aristas, aristas_visitadas):
    for a in aristas:
        if a not in aristas_visitadas:
            return a
    return None

def incluir_vertice(vertice, aristas, aristas_visitadas):
    nuevas_visitadas = aristas_visitadas.copy()
    for (v, w) in aristas:
        if v == vertice or w == vertice:
            nuevas_visitadas.add((v, w))
    return nuevas_visitadas

def resolver_ejercicio(solucion, mejorsol, aristas_visitadas, aristas):

    # caso base
    if len(aristas_visitadas) == len(aristas):
        if len(solucion) < len(mejorsol):
           return solucion.copy()
        else:
            return mejorsol

    # poda: no hay algo mejor, corto
    if len(solucion) >= len(mejorsol):
        return mejorsol

    # decisión: agarro UNA arista sin cubrir (cualquiera)
    (v, w) = arista_sin_cubrir(aristas, aristas_visitadas)

    # caso 1: Incluyo v
    nuevas_visitadas_v = incluir_vertice(v, aristas, aristas_visitadas)
    solucion.add(v)
    resolver_ejercicio(solucion, mejorsol, nuevas_visitadas_v, aristas)
    # si no sirve
    solucion.remove(v)

    # caso 2: Incluyo w
    nuevas_visitadas_w = incluir_vertice(w, aristas, aristas_visitadas)
    solucion.add(w)
    resolver_ejercicio(solucion, mejorsol, nuevas_visitadas_w, aristas)
    solucion.remove(w)

    return mejorsol