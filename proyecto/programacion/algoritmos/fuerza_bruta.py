"""¿Qué tramo consecutivo acumula la mayor pérdida?

Recibe d, una lista de diferencias locales, y devuelve (ms, inicio, fin).
Prueba todos los tramos no vacíos con fin exclusivo. Reutiliza la suma al
alargar cada inicio y sirve de comprobación para los métodos más rápidos.
Los empates conservan el primer inicio y, después, el primer fin.
Tiempo O(n²) y memoria auxiliar O(1).
"""
if __package__:
    from .comunes import segmentos_ejemplo, validar_tramo
else:
    from comunes import segmentos_ejemplo, validar_tramo


def exhaustiva(d):
    """Cada inicio comparte la suma acumulada con los fines sucesivos."""
    validar_tramo(d)
    ganador = (d[0], 0, 1)
    for i in range(len(d)):
        suma = 0
        for j in range(i, len(d)):
            suma += d[j]
            if suma > ganador[0]:
                ganador = (suma, i, j + 1)
    return ganador


if __name__ == "__main__":
    d = segmentos_ejemplo()
    print(f"V3 frente a V2 · d[67:73] = {d} ms")
    print(f"Fuerza bruta (ms, inicio, fin exclusivo) con índices del ejemplo: {exhaustiva(d)}")
