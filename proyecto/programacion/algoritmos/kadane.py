"""¿Qué tramo consecutivo acumula la mayor pérdida en una sola pasada?

Recibe d y devuelve (ms, inicio, fin exclusivo) para un tramo no vacío.
Solo necesita la mejor suma que termina en la posición anterior: si es
negativa, conviene reiniciar. En cero se conserva el inicio más temprano.
Tiempo O(n) y memoria auxiliar O(1), más O(n) si se guardan todos los pasos.
"""
if __package__:
    from .comunes import segmentos_ejemplo, validar_tramo
else:
    from comunes import segmentos_ejemplo, validar_tramo


def kadane(d, pasos=None):
    """Conserva la mejor suma que termina en el segmento actual."""
    validar_tramo(d)
    ganador = None
    suma, inicio = 0, 0
    for i, valor in enumerate(d):
        anterior = suma
        reinicia = anterior < 0  # Conserva el inicio más temprano cuando suma cero.
        if reinicia:
            suma, inicio = 0, i
        suma += valor
        actual = (suma, inicio, i + 1)
        if ganador is None or suma > ganador[0]:
            ganador = actual
        if pasos is not None:
            pasos.append((anterior, reinicia, actual, ganador))
    return ganador


if __name__ == "__main__":
    d = segmentos_ejemplo()
    pasos = []
    resultado = kadane(d, pasos)
    print(f"V3 frente a V2 · d[67:73] = {d} ms")
    print(f"Kadane (ms, inicio, fin exclusivo) con índices del ejemplo: {resultado}")
    print(f"Pasos (suma anterior, reinicia, tramo actual, mejor tramo): {pasos}")
