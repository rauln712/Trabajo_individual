"""¿Está el tramo de mayor pérdida a la izquierda, a la derecha o cruzando el centro?

Recibe d y devuelve (ms, inicio, fin exclusivo) para un tramo no vacío.
Divide el problema en dos mitades y combina ambos resultados con el mejor
tramo cruzado. Esto permite ilustrar la recursividad y mejorar la búsqueda
por fuerza bruta. Tiempo O(n log n) y memoria auxiliar O(log n) por la pila.
"""
if __package__:
    from .comunes import segmentos_ejemplo, validar_tramo
else:
    from comunes import segmentos_ejemplo, validar_tramo


def mejor(*resultados):
    """Prefiere más milisegundos, después un inicio y un fin más tempranos."""
    return max(resultados, key=lambda r: (r[0], -r[1], -r[2]))


def divide_y_venceras(d):
    """El mejor intervalo está a un lado o cruza el centro."""
    validar_tramo(d)

    def resolver(inicio, fin):
        if fin - inicio == 1:
            return d[inicio], inicio, fin
        medio = (inicio + fin) // 2
        izquierda = resolver(inicio, medio)
        derecha = resolver(medio, fin)
        # Para cruzar el centro hay que unir un sufijo y un prefijo adyacentes.
        sufijo = (d[medio - 1], medio - 1, medio)
        suma = 0
        for i in range(medio - 1, inicio - 1, -1):
            suma += d[i]
            sufijo = mejor(sufijo, (suma, i, medio))
        prefijo = (d[medio], medio, medio + 1)
        suma = 0
        for j in range(medio, fin):
            suma += d[j]
            prefijo = mejor(prefijo, (suma, medio, j + 1))
        cruce = (sufijo[0] + prefijo[0], sufijo[1], prefijo[2])
        return mejor(izquierda, derecha, cruce)

    return resolver(0, len(d))


if __name__ == "__main__":
    d = segmentos_ejemplo()
    print(f"V3 frente a V2 · d[67:73] = {d} ms")
    print(f"Divide y vencerás (ms, inicio, fin exclusivo) con índices del ejemplo: {divide_y_venceras(d)}")
