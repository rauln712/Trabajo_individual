"""Pruebas reproducibles de resultados, límites y trazas de RaceTrace."""
from itertools import accumulate, permutations
from random import Random
from statistics import median

from algoritmos.clasificacion_tramo import clasificar_tramo
from algoritmos.comunes import diferencia_acumulada, diferencias, diferencias_locales, leer
from algoritmos.divide_y_venceras import divide_y_venceras
from algoritmos.fuerza_bruta import exhaustiva
from algoritmos.kadane import kadane
from algoritmos.ventana_deslizante import ventana
from algoritmos.vuelta_teorica import vuelta_teorica
from algoritmos.zona_recurrente import recurrente
from generar import ANCHOS, medir_eficiencia


def comprobar_ventana(d, k):
    pasos = []
    resultado = ventana(d, k, pasos)
    assert len(pasos) == len(d) - k + 1
    mejor = None
    for inicio, (actual, registrado, cambio) in enumerate(pasos):
        candidato = (sum(d[inicio:inicio + k]), inicio, inicio + k)
        if mejor is None or candidato[0] > mejor[0]:
            mejor = candidato
        assert actual == candidato and registrado == mejor
        assert cambio == ((inicio - 1, inicio + k - 1) if inicio else None)
    assert resultado == mejor == ventana(d, k)


def comprobar(d, anchos=()):
    pasos = []
    esperado = exhaustiva(d)
    assert kadane(d, pasos) == kadane(d) == divide_y_venceras(d) == esperado
    assert len(pasos) == len(d)
    anterior = 0
    mejor = None
    for i, paso in enumerate(pasos):
        anterior_registrado, reinicia, actual, registrado = paso
        # Oráculo independiente: prueba todos los inicios del tramo que termina aquí.
        suma = 0
        candidato = (d[i], i, i + 1)
        for inicio in range(i, -1, -1):
            suma += d[inicio]
            if suma >= candidato[0]:
                candidato = (suma, inicio, i + 1)
        if mejor is None or candidato[0] > mejor[0]:
            mejor = candidato
        assert actual == candidato and registrado == mejor
        assert anterior_registrado == anterior and reinicia == (anterior < 0)
        anterior = candidato[0]
    assert mejor == esperado
    for k in {1, min(30, len(d)), len(d), max(1, len(d) // 2), *anchos}:
        comprobar_ventana(d, k)


def comprobar_recurrentes(tiempos):
    for ref, base in tiempos.items():
        deltas = {v: diferencia_acumulada(t, base) for v, t in tiempos.items() if v != ref}
        for k in (1, *ANCHOS, len(base) - 1):
            candidatos = []
            for inicio in range(len(base) - k):
                valores = [d[inicio + k] - d[inicio] for d in deltas.values()]
                candidatos.append((median(valores), inicio, inicio + k))
            esperado = max(candidatos, key=lambda candidato: candidato[0])
            detalle = {}
            assert recurrente(tiempos, ref, k, detalle) == esperado
            _, a, b = esperado
            valores = [(v, d[b] - d[a]) for v, d in deltas.items()]
            assert detalle["perdidas"] == valores
            assert detalle["ordenadas"] == sorted(valores, key=lambda par: par[1])
            assert detalle["centros"] == (2, 3)
            assert detalle["positivas"] == sum(valor > 0 for _, valor in valores)
    detalle = {}
    assert recurrente({2: [0, 5], 3: [0, 3]}, 2, 1, detalle) == (-2, 0, 1)
    assert detalle["centros"] == (0,)


def comprobar_control(metros, tiempos):
    delta = diferencia_acumulada(tiempos[3], tiempos[2])
    d = diferencias_locales(delta)
    assert len(metros) == 436 and len(d) == 435 and delta[-1] == 358
    assert exhaustiva(d) == divide_y_venceras(d) == kadane(d) == (785, 69, 405)
    assert (delta[69], delta[405]) == (-280, 505)
    pasos = []
    assert ventana(d, 30, pasos) == (286, 185, 215)
    assert clasificar_tramo(tiempos, 185, 215)[0][1] == 2
    invertida = diferencias(tiempos[2], tiempos[3])
    assert ventana(invertida, 30) == (190, 58, 88)
    assert [v for _, v in clasificar_tramo(tiempos, 58, 88)] == [3, 6, 7, 4, 8, 5, 2]
    assert (delta[185], delta[215]) == (68, 354)
    assert (d[184], d[214], d[185], d[215]) == (2, 30, 1, -5)
    assert pasos[184:187] == [
        ((258, 184, 214), (258, 184, 214), (183, 213)),
        ((286, 185, 215), (286, 185, 215), (184, 214)),
        ((280, 186, 216), (286, 185, 215), (185, 215)),
    ]
    detalle = {}
    assert recurrente(tiempos, 2, 30, detalle) == (324.5, 188, 218)
    assert [valor for _, valor in detalle["perdidas"]] == [279, 370, 373, 199, 423, 243]
    assert vuelta_teorica(tiempos) == {
        "tercios": [(0, 145, 36240, 3), (145, 290, 32947, 2), (290, 435, 36929, 2)],
        "mejor_real": (106195, 2), "total": 106116, "mejora": 79,
    }
    return d


def comprobar_empates_y_negativos():
    negativos = [-8, -2, -4, -2]
    for metodo in (exhaustiva, divide_y_venceras, kadane):
        assert metodo([0, 5, 0]) == (5, 0, 2)
        assert metodo(negativos) == (-2, 1, 2)
    assert ventana([0, 5, 0], 2) == (5, 0, 2)
    assert ventana(negativos, 1) == (-2, 1, 2)
    assert ventana(negativos, len(negativos)) == (-16, 0, 4)
    tiempos = {2: [0, 5, 10], 3: [0, 3, 6], 4: [0, 4, 8]}
    assert recurrente(tiempos, 2, 1) == (-1.5, 0, 1)


def comprobar_invalida(funcion, *args):
    try:
        funcion(*args)
    except ValueError:
        return
    raise AssertionError(f"{funcion.__name__} debe rechazar {args}")


def comprobar_entradas_invalidas():
    for metodo in (exhaustiva, divide_y_venceras, kadane):
        comprobar_invalida(metodo, [])
    for ancho in (-1, 0, 3, 1.5, True):
        comprobar_invalida(ventana, [1, 2], ancho)
        comprobar_invalida(recurrente, {2: [0, 1, 2], 3: [0, 2, 5]}, 2, ancho)
    comprobar_invalida(ventana, [], 1)
    comprobar_invalida(diferencias, [0, 1], [0])
    comprobar_invalida(diferencias, [0], [0])
    comprobar_invalida(recurrente, {2: [0, 1]}, 2, 1)
    comprobar_invalida(recurrente, {2: [0, 1], 3: [0, 1]}, 4, 1)
    comprobar_invalida(recurrente, {2: [0, 1], 3: [0, 1, 2]}, 2, 1)


def comprobar_tercios():
    empatadas = {8: [10, 11, 13, 16, 20], 4: [2, 3, 5, 8, 12]}
    assert clasificar_tramo(empatadas, 0, 2) == [(3, 4), (3, 8)]
    assert vuelta_teorica(empatadas) == {
        "tercios": [(0, 1, 1, 4), (1, 2, 2, 4), (2, 4, 7, 4)],
        "mejor_real": (10, 4), "total": 10, "mejora": 0,
    }
    dominantes = {7: [0, 2, 4, 6], 5: [1, 2, 3, 4]}
    resultado = vuelta_teorica(dominantes)
    assert [v for _, _, _, v in resultado["tercios"]] == [5, 5, 5]
    assert resultado["mejor_real"] == (3, 5) and resultado["mejora"] == 0
    for tiempos in ({}, {2: []}, {2: [0, 1, 2]}, {2: [0, 1, 2, 3], 3: [0, 1]}):
        comprobar_invalida(vuelta_teorica, tiempos)
    for inicio, fin in ((-1, 1), (2, 2), (2, 5)):
        comprobar_invalida(clasificar_tramo, empatadas, inicio, fin)
    comprobar_invalida(clasificar_tramo, {}, 0, 1)
    comprobar_invalida(clasificar_tramo, {2: [0, 1], 3: []}, 0, 1)

    azar = Random(79)
    for n in range(3, 25):
        tiempos = {v: list(accumulate(azar.randint(1, 50) for _ in range(n + 1)))
                   for v in range(2, 9)}
        resultado = vuelta_teorica(tiempos)
        tercios = resultado["tercios"]
        assert [a for a, _, _, _ in tercios] + [tercios[-1][1]] == [0, n // 3, 2 * n // 3, n]
        for inicio, fin, ms, vuelta in tercios:
            assert (ms, vuelta) == clasificar_tramo(tiempos, inicio, fin)[0]
        assert resultado["total"] <= resultado["mejor_real"][0]


def main():
    metros, tiempos = leer()
    for vuelta, ref in permutations(tiempos, 2):
        d = diferencias(tiempos[vuelta], tiempos[ref])
        assert sum(d) == tiempos[vuelta][-1] - tiempos[ref][-1]
        comprobar(d, ANCHOS)
    especiales = [
        [-8, -2, -4], [0, 0], [1], [1, -1, 1], [4, 5, 6],
        [350, -500, 240, -40, 280, -300]
    ]
    for d in especiales:
        comprobar(d)
    azar = Random(77)
    for _ in range(1000):
        comprobar([azar.randint(-10, 10) for _ in range(azar.randint(1, 60))])
    comprobar_empates_y_negativos()
    comprobar_entradas_invalidas()
    comprobar_recurrentes(tiempos)
    comprobar_tercios()
    real = comprobar_control(metros, tiempos)
    print("OK | 42 parejas reales, 6 casos especiales y 1000 listas simuladas.")
    print("OK | Resultados de control, empates, negativos, anchos, entradas inválidas y trazas.")
    print("OK | Clasificación del tramo y vuelta teórica de Jerez. Empates, cortes y límites verificados.")
    print("Mediana de 5 repeticiones por algoritmo (ms), sin registrar pasos.")
    print("     n  Origen                     Exhaustiva  Divide y vencerás      Kadane")
    for n, origen, tiempos_ms in medir_eficiencia(real):
        valores = "   ".join(f"{valor:12.4f}" for valor in tiempos_ms)
        print(f"{n:6}  {origen:24} {valores}")


if __name__ == "__main__":
    main()
