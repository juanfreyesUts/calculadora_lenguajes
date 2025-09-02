def pertenencia(lista_a, lista_b):
    set_a, set_b = set(lista_a), set(lista_b)
    comunes = set_b & set_a
    return f"Elementos de B en A: {', '.join(comunes)}" if comunes else "Ningún elemento pertenece"

def union(lista_a, lista_b):
    return f"Unión: {sorted(set(lista_a) | set(lista_b))}"

def interseccion(lista_a, lista_b):
    inter = set(lista_a) & set(lista_b)
    return f"Intersección: {list(inter)}" if inter else "∅"

def complemento(lista_a, lista_b):
    comp = set(lista_b) - set(lista_a)
    return f"Complemento: {list(comp)}" if comp else "∅"

def diferencia_absoluta(lista_a, lista_b):
    dif = set(lista_a) - set(lista_b)
    return f"Diferencia absoluta: {list(dif)}" if dif else "∅"

def diferencia_simetrica(lista_a, lista_b):
    dif = set(lista_a) ^ set(lista_b)
    return f"Diferencia simétrica: {list(dif)}" if dif else "∅"
