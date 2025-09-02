def concatenacion_lenguajes(lista_a, lista_b):
    return [x + y for x in lista_a for y in lista_b]

def potencia_lenguaje(lista, n):
    if n == 0:
        return ["ε"]
    resultado = lista[:]
    for _ in range(n-1):
        nuevo = []
        for x in resultado:
            for y in lista:
                nuevo.append(x + y)
        resultado = nuevo
    return resultado

def reflexion_lenguaje(lista):
    return [palabra[::-1] for palabra in lista]

def union_lenguajes(lista_a, lista_b):
    return list(set(lista_a) | set(lista_b))

def resta_lenguajes(lista_a, lista_b):
    return [x for x in lista_a if x not in lista_b]

def clausula_kleene(lista, m=3):
    resultado = {""}
    for longitud in range(1, m+1):
        combinaciones = [[]]
        for _ in range(longitud):
            nuevas = []
            for prefijo in combinaciones:
                for simbolo in lista:
                    nuevas.append(prefijo + [simbolo])
            combinaciones = nuevas
        for c in combinaciones:
            resultado.add("".join(c))
    return list(resultado)

def clausula_positiva(lista, m=3):
    resultado = set()
    for longitud in range(1, m+1):
        combinaciones = [[]]
        for _ in range(longitud):
            nuevas = []
            for prefijo in combinaciones:
                for simbolo in lista:
                    nuevas.append(prefijo + [simbolo])
            combinaciones = nuevas
        for c in combinaciones:
            resultado.add("".join(c))
    return list(resultado)
