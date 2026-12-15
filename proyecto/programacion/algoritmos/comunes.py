"""Lee los puntos de paso y calcula cuánto cambia la ventaja en cada segmento.

La entrada es el CSV de Jerez, con tiempos acumulados por vuelta en los mismos
puntos. D guarda la diferencia en cada punto y d el cambio entre puntos vecinos.
Un valor positivo es retraso en D y pérdida en d. Así se pueden sumar tramos
sin contar varias veces el tiempo anterior. Cada recorrido cuesta O(n) en
tiempo y espacio para n puntos, con un número fijo de vueltas.
"""
import csv
from pathlib import Path


def leer_datos():
    """Devuelve los puntos GPS y los tiempos acumulados de la sesión."""
    ruta_csv = Path(__file__).resolve().parents[2] / "datos" / "jerez.csv"
    with ruta_csv.open(encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))
    puntos = [(float(fila["distancia_m"]), float(fila["x_m"]), float(fila["y_m"]))
              for fila in filas]
    tiempos = {v: [int(fila[f"v{v}_ms"]) for fila in filas] for v in range(2, 9)}
    return puntos, tiempos


def leer():
    puntos, tiempos = leer_datos()
    metros = [punto[0] for punto in puntos]
    return metros, tiempos


def parcial(tiempos_vuelta, inicio, fin):
    """Duración en milisegundos entre dos puntos de una vuelta."""
    return tiempos_vuelta[fin] - tiempos_vuelta[inicio]


def validar_vueltas(tiempos, minimo_segmentos=1):
    """Devuelve el número de segmentos de las vueltas alineadas."""
    if not tiempos:
        raise ValueError("Se necesita al menos una vuelta")
    n = len(next(iter(tiempos.values()))) - 1
    if n < minimo_segmentos or any(len(vuelta) != n + 1 for vuelta in tiempos.values()):
        raise ValueError(f"Se necesitan vueltas alineadas con al menos {minimo_segmentos} segmentos")
    return n


def diferencia_acumulada(vuelta, referencia):
    """D[i] es el retraso de la vuelta analizada al pasar por el punto i."""
    if len(vuelta) != len(referencia) or len(vuelta) < 2:
        raise ValueError("Se necesitan dos vueltas alineadas con al menos dos puntos")
    return [analizado - base for analizado, base in zip(vuelta, referencia)]


def diferencias_locales(delta):
    """d[i] indica cuánto cambia el retraso entre los puntos i e i+1."""
    d = []
    for i in range(len(delta) - 1):
        cambio = delta[i + 1] - delta[i]
        d.append(cambio)
    return d


def diferencias(vuelta, referencia):
    """Los tiempos de entrada son acumulados en puntos comunes de la pista."""
    return diferencias_locales(diferencia_acumulada(vuelta, referencia))


def validar_tramo(d):
    if len(d) == 0:
        raise ValueError("Se necesita al menos un segmento")


def validar_ventana(k, n):
    if type(k) is not int or not 1 <= k <= n:
        raise ValueError("El ancho debe ser un entero entre 1 y el número de segmentos")


def segmentos_ejemplo():
    """Selecciona los mismos seis segmentos reales para las demostraciones."""
    _, tiempos = leer_datos()
    return diferencias(tiempos[3], tiempos[2])[67:73]


if __name__ == "__main__":
    _, tiempos = leer_datos()
    vuelta, referencia = tiempos[3], tiempos[2]
    delta = diferencia_acumulada(vuelta, referencia)
    d = diferencias_locales(delta)
    print("V3 frente a V2, en milisegundos:")
    for i in (67, 68):
        print(f"D[{i}] = {vuelta[i]} - {referencia[i]} = {delta[i]:+d} ms")
    print(f"d[67] = {delta[68]} - ({delta[67]}) = {d[67]:+d} ms")
    print(f"d[67:73] = {d[67:73]}")
