"""¿Qué bloque de exactamente k segmentos acumula la mayor pérdida?

Recibe d y un entero k entre 1 y n. Devuelve (ms, inicio, fin exclusivo).
Al mover el bloque se quita un valor y se añade otro para reutilizar la
suma. Si dos ventanas empatan, se conserva la que aparece antes.
Tiempo O(n) y memoria auxiliar O(1), más O(n − k + 1) si se guardan los pasos.
"""
from datos import segmentos_ejemplo


def validar_ventana(k, n):
    if type(k) is not int or not 1 <= k <= n:
        raise ValueError("El ancho debe ser un entero entre 1 y el número de segmentos")


def ventana(d, k, pasos=None):
    """Retira el segmento que sale y añade el que entra."""
    validar_ventana(k, len(d))
    suma = sum(d[i] for i in range(k))
    ganador = (suma, 0, k)
    if pasos is not None:
        pasos.append((ganador, ganador, None))
    for entra in range(k, len(d)):
        sale = entra - k
        suma = suma - d[sale] + d[entra]
        actual = (suma, sale + 1, entra + 1)
        if suma > ganador[0]:
            ganador = actual
        if pasos is not None:
            pasos.append((actual, ganador, (sale, entra)))
    return ganador


if __name__ == "__main__":
    d = segmentos_ejemplo()
    k = 2
    pasos = []
    resultado = ventana(d, k, pasos)
    print(f"V3 frente a V2 · d[67:73] = {d} ms")
    print(f"Ventana k={k} (ms, inicio, fin exclusivo) con índices del ejemplo: {resultado}")
    print(f"Pasos (ventana actual, mejor ventana, índices que salen y entran): {pasos}")
