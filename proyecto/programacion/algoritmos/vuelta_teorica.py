"""Combina los tiempos mínimos de tres tercios. Tiempo O(m) para m vueltas."""

if __package__:
    from .comunes import leer, parcial, validar_vueltas
else:
    from comunes import leer, parcial, validar_vueltas


def mejor_parcial(tiempos, inicio, fin):
    """El tiempo menor gana. A igualdad gana el número de vuelta menor."""
    return min((parcial(serie, inicio, fin), vuelta) for vuelta, serie in tiempos.items())


def vuelta_teorica(tiempos):
    """Devuelve tercio a tercio, mejor vuelta real, suma teórica y mejora."""
    n = validar_vueltas(tiempos, minimo_segmentos=3)
    cortes = (0, n // 3, (2 * n) // 3, n)
    tercios = []
    for inicio, fin in zip(cortes, cortes[1:]):
        ms, vuelta = mejor_parcial(tiempos, inicio, fin)
        tercios.append((inicio, fin, ms, vuelta))

    mejor_real = mejor_parcial(tiempos, 0, n)
    total = sum(ms for _, _, ms, _ in tercios)
    return {"tercios": tercios, "mejor_real": mejor_real, "total": total,
            "mejora": mejor_real[0] - total}


if __name__ == "__main__":
    _, tiempos = leer()
    resultado = vuelta_teorica(tiempos)
    for inicio, fin, ms, vuelta in resultado["tercios"]:
        print(f"[{inicio}, {fin}) · V{vuelta} · {ms} ms")
    print(f"Suma de los tercios {resultado['total']} ms · mejora {resultado['mejora']} ms")
