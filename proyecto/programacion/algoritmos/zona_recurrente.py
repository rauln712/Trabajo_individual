"""¿En qué ventana común es mayor la pérdida típica frente a una referencia?

Recibe los tiempos acumulados por vuelta, la referencia y el ancho k.
Devuelve (mediana en ms, inicio, fin exclusivo) y puede guardar el detalle.
La mediana reduce el peso de una vuelta extrema. Si hay empate, gana el
inicio más temprano. Para n segmentos y m vueltas comparadas, se ordenan
m valores por ventana: tiempo O((n − k + 1)m log m) y memoria auxiliar O(m).
"""
if __package__:
    from .comunes import leer_datos, validar_ventana
else:
    from comunes import leer_datos, validar_ventana


def recurrente(tiempos, ref, k, detalle=None):
    """Ordena las pérdidas en cada ventana para calcular su mediana."""
    if ref not in tiempos or len(tiempos) < 2:
        raise ValueError("Se necesita una referencia y al menos otra vuelta")
    base = tiempos[ref]
    validar_ventana(k, len(base) - 1)
    if any(len(vuelta) != len(base) for vuelta in tiempos.values()):
        raise ValueError("Todas las vueltas deben estar alineadas")

    ganador = None
    for inicio in range(len(base) - k):
        fin = inicio + k
        parcial_base = base[fin] - base[inicio]
        perdidas = [(v, t[fin] - t[inicio] - parcial_base)
                    for v, t in tiempos.items() if v != ref]
        ordenadas = sorted(perdidas, key=lambda par: par[1])
        centro = len(ordenadas) // 2
        indices_centrales = (centro,)
        central = ordenadas[centro][1]
        if len(ordenadas) % 2 == 0:
            indices_centrales = (centro - 1, centro)
            central = (ordenadas[centro - 1][1] + central) / 2
        candidato = (central, inicio, fin)
        if ganador is None or candidato[0] > ganador[0]:
            ganador = candidato
            if detalle is not None:
                detalle["perdidas"] = perdidas
                detalle["ordenadas"] = ordenadas
                detalle["centros"] = indices_centrales
                detalle["positivas"] = sum(valor > 0 for _, valor in perdidas)
    return ganador


if __name__ == "__main__":
    _, tiempos = leer_datos()
    ref, k = 2, 30
    detalle = {}
    resultado = recurrente(tiempos, ref, k, detalle)
    print(f"Seis vueltas frente a V{ref} · k={k}")
    print(f"Zona recurrente (mediana en ms, inicio, fin exclusivo): {resultado}")
    print(f"Pérdidas ordenadas (vuelta, ms): {detalle['ordenadas']}")
