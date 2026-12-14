"""RaceTrace ? EDAT II. Python 3.9 o posterior, sin dependencias.

Un resultado es (milisegundos, inicio, fin). Incluye el segmento de ?ndice
inicio y excluye el de ?ndice fin. En un empate se prefiere el inicio m?s
temprano y despu?s el fin m?s temprano. Exigimos un tramo no vac?o.
"""
# Los imports conservan la API anterior y apuntan a las funciones de cada módulo.
from algoritmos.comunes import (diferencia_acumulada, diferencias, diferencias_locales,
                                leer, leer_datos, validar_tramo, validar_ventana)
from algoritmos.divide_y_venceras import divide_y_venceras, mejor
from algoritmos.fuerza_bruta import exhaustiva
from algoritmos.kadane import kadane
from algoritmos.ventana_deslizante import ventana
from algoritmos.zona_recurrente import recurrente


def main():
    metros, tiempos = leer()
    ref, vuelta, k = 2, 3, 30   # cambia estos valores para experimentar
    d = diferencias(tiempos[vuelta], tiempos[ref])
    print(f"V{vuelta} frente a V{ref} | meta {sum(d):+d} ms | {len(d)} segmentos")
    for nombre, resultado in [
        ("Fuerza bruta", exhaustiva(d)),
        ("Divide y vencerás", divide_y_venceras(d)),
        ("Kadane", kadane(d)),
        (f"Ventana de {k} segmentos", ventana(d, k)),
        ("Mediana de las otras seis vueltas", recurrente(tiempos, ref, k)),
    ]:
        ms, i, j = resultado
        print(f"{nombre:35} {ms:+7.1f} ms  {metros[i]:7.1f} a {metros[j]:7.1f} m")


if __name__ == "__main__":
    main()
