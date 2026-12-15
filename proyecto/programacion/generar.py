"""Genera un visor autónomo de RaceTrace con los cálculos hechos en Python."""
import inspect
import json
from itertools import permutations
from pathlib import Path
from random import Random
from statistics import median
from timeit import repeat

from algoritmos.clasificacion_tramo import clasificar_tramo
from algoritmos.comunes import diferencia_acumulada, diferencias_locales, leer_datos, parcial
from algoritmos.divide_y_venceras import divide_y_venceras
from algoritmos.fuerza_bruta import exhaustiva
from algoritmos.kadane import kadane
from algoritmos.ventana_deslizante import ventana
from algoritmos.vuelta_teorica import mejor_parcial, vuelta_teorica
from algoritmos.zona_recurrente import recurrente


ANCHOS = (10, 20, 30, 40, 50, 60)  # Segmentos de unos diez metros.
METODOS_LIBRES = (exhaustiva, divide_y_venceras, kadane)


def medir_eficiencia(d_real):
    """Compara los métodos libres en las mismas listas, sin registrar pasos."""
    azar = Random(77)
    entradas = [("Jerez · V3 frente a V2", d_real)]
    for n in (100, 1000, 2000):
        entradas.append(("Simulada · semilla 77", [azar.randint(-50, 50) for _ in range(n)]))
    mediciones = []
    for origen, datos in sorted(entradas, key=lambda entrada: len(entrada[1])):
        tiempos_ms = []
        for metodo in METODOS_LIBRES:
            segundos = repeat(lambda: metodo(datos), repeat=5, number=1)
            tiempos_ms.append(median(segundos) * 1000)
        mediciones.append((len(datos), origen, tiempos_ms))
    return mediciones


def parciales(analizada, base, resultado):
    _, inicio, fin = resultado
    return parcial(analizada, inicio, fin), parcial(base, inicio, fin)


def preparar_pareja(analizada, base):
    delta = diferencia_acumulada(analizada, base)
    d = diferencias_locales(delta)
    pasos = []
    resultado = kadane(d, pasos)
    metodos = [exhaustiva(d), divide_y_venceras(d), resultado]
    if any(candidato != resultado for candidato in metodos):
        raise ValueError("Los tres métodos libres deben coincidir en suma e índices")
    libre = {"resultado": resultado, "pasos": pasos, "metodos": metodos,
             "parciales": parciales(analizada, base, resultado)}

    fijas = {}
    for ancho in ANCHOS:
        pasos = []
        resultado = ventana(d, ancho, pasos)
        fijas[ancho] = {"resultado": resultado, "pasos": pasos,
                        "parciales": parciales(analizada, base, resultado)}
    return {"D": delta, "d": d, "libre": libre, "fijas": fijas}


def preparar_datos():
    puntos, tiempos = leer_datos()
    parejas = {}
    for vuelta, ref in permutations(tiempos, 2):
        parejas[f"{vuelta}-{ref}"] = preparar_pareja(tiempos[vuelta], tiempos[ref])

    intervalos = {tuple(fija["resultado"][1:]) for pareja in parejas.values()
                  for fija in pareja["fijas"].values()}
    clasificaciones = {f"{inicio}-{fin}": clasificar_tramo(tiempos, inicio, fin)
                       for inicio, fin in sorted(intervalos)}

    recurrentes = {}
    for ref in tiempos:
        recurrentes[ref] = {}
        for ancho in ANCHOS:
            detalle = {}
            detalle["resultado"] = recurrente(tiempos, ref, ancho, detalle)
            recurrentes[ref][ancho] = detalle

    funciones = (*METODOS_LIBRES, ventana, recurrente, diferencia_acumulada, diferencias_locales,
                 vuelta_teorica, mejor_parcial)
    return {
        "puntos": puntos,
        "tiempos": tiempos,
        "anchos": ANCHOS,
        "parejas": parejas,
        "recurrentes": recurrentes,
        "clasificaciones": clasificaciones,
        "teorica": vuelta_teorica(tiempos),
        "codigo": {funcion.__name__: inspect.getsource(funcion) for funcion in funciones},
        "mediciones": medir_eficiencia(parejas["3-2"]["d"]),
    }


def main():
    programacion = Path(__file__).resolve().parent
    ruta_plantilla = programacion / "plantillas" / "visor.html"
    plantilla = ruta_plantilla.read_text(encoding="utf-8")
    datos = json.dumps(preparar_datos(), ensure_ascii=False, separators=(",", ":"))
    datos = datos.replace("<", "\\u003c")  # Evita que el contenido cierre la etiqueta script.
    carpeta_visor = programacion.parent / "visor"
    carpeta_visor.mkdir(exist_ok=True)
    destino = carpeta_visor / "RaceTrace.html"
    destino.write_text(plantilla.replace("__RACETRACE_DATOS__", datos), encoding="utf-8")
    print(f"Visor generado: {destino}")


if __name__ == "__main__":
    main()
