"""Compara m vueltas en los mismos dos puntos. Tiempo O(m log m)."""

if __package__:
    from .comunes import leer, parcial, validar_vueltas
else:
    from comunes import leer, parcial, validar_vueltas


def clasificar_tramo(tiempos, inicio, fin):
    """Devuelve pares (milisegundos, vuelta) ordenados por tiempo y número."""
    n = validar_vueltas(tiempos)
    if not 0 <= inicio < fin <= n:
        raise ValueError("El intervalo debe contener al menos un segmento de la vuelta")
    return sorted((parcial(serie, inicio, fin), vuelta) for vuelta, serie in tiempos.items())


if __name__ == "__main__":
    _, tiempos = leer()
    for ms, vuelta in clasificar_tramo(tiempos, 0, 1):
        print(f"V{vuelta} · {ms} ms en el primer segmento")
