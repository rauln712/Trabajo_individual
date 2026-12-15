# Funcionamiento de RaceTrace

RaceTrace localiza dónde cambia la ventaja entre vueltas de una sesión real de Jerez. El visor abre en V3 frente a V2 y compara ventanas de unos 300 m. **Ver cómo se calcula** reproduce los estados guardados por los algoritmos Python.

## Del CSV al visor

El programa principal lee los tiempos desde [jerez.csv](../datos/jerez.csv) mediante [comunes.py](../programacion/algoritmos/comunes.py). Los módulos de [algoritmos](../programacion/algoritmos/) calculan los tramos y guardan los pasos cuando se les pide. [comprobar.py](../programacion/comprobar.py) contrasta resultados y mide los tres métodos de búsqueda libre.

[generar.py](../programacion/generar.py) ejecuta las funciones, extrae su código con `inspect.getsource` e inserta los datos y las trazas en la [plantilla HTML](../programacion/plantillas/visor.html). Escribe el resultado en [visor/RaceTrace.html](../visor/RaceTrace.html), que se abre con doble clic sin servidor ni paquetes adicionales. El CSV y la plantilla se localizan con rutas relativas al archivo Python. Los comandos de Windows están en el [README](../README.md).

Si el lanzador no detecta una instalación de Python 3.12 por usuario, puedes usar su ruta directamente. Sustituye `generar.py` por el script que quieras ejecutar.

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" .\programacion\generar.py
```

## Ejecutar y depurar por separado

Desde `proyecto/`, ejecuta el archivo cuyo cálculo quieras seguir.

```powershell
python .\programacion\algoritmos\comunes.py
python .\programacion\algoritmos\fuerza_bruta.py
python .\programacion\algoritmos\kadane.py
python .\programacion\algoritmos\ventana_deslizante.py
python .\programacion\algoritmos\divide_y_venceras.py
python .\programacion\algoritmos\zona_recurrente.py
python .\programacion\algoritmos\clasificacion_tramo.py
python .\programacion\algoritmos\vuelta_teorica.py
```

Los cuatro métodos de tramos usan `d[67:73]` de V3 frente a V2 y devuelven índices relativos a esa lista de seis segmentos. La ventana usa `k = 2`. La demostración de zona recurrente usa la vuelta completa, las seis vueltas frente a V2 y `k = 30`.

Para empezar con el depurador de VS Code, abre `comunes.py`, pon un punto de interrupción en `cambio = delta[i + 1] - delta[i]` y ejecuta el **Archivo de Python actual**. Añade la condición `i == 67` al punto de interrupción para parar en el primer segmento del ejemplo. Pulsa **F10** para ejecutar la línea y revisa `delta`, `i` y `cambio` en Variables.

## Análisis de la vuelta

En cada punto, `D[i] = tiempo_analizada[i] − tiempo_referencia[i]`. Un valor positivo indica retraso. El array de parciales es `d[i] = D[i+1] − D[i]`. La pérdida entre A y B es `D[B] − D[A]`, equivalente a sumar `d[A:B]`. Los intervalos son no vacíos y se recorren de meta a meta. Ante empate gana el inicio más temprano y después el fin más temprano.

| Pregunta | Cálculo en Python | Tiempo y memoria auxiliar |
|---|---|---|
| ¿Dónde pierdo más? | Fuerza bruta prolonga cada inicio. Divide y vencerás combina el mejor tramo izquierdo, derecho o cruzado. Kadane guarda la mejor suma que termina en el segmento actual. | O(n²) y O(1), O(n log n) y O(log n), O(n) y O(1), respectivamente. |
| ¿Qué distancia reviso? | Ventana deslizante. Al avanzar, resta el segmento que sale y añade el que entra. | O(n) y O(1). |
| ¿Se repite? | Compara las seis vueltas con la referencia en cada ventana común. Ordena sus pérdidas y selecciona la mayor mediana. | O((n − k + 1)m log m) y O(m). |
| ¿Cómo sería la vuelta teórica? | Busca el menor tiempo de cada tercio y suma los tres mínimos. | O(m) y O(1). |

`n` es el número de segmentos, `k` el ancho de ventana y `m` el número de vueltas comparadas. Kadane y la ventana deslizante guardan pasos opcionales para la pizarra. Ese registro usa O(n) y O(n − k + 1) espacio, respectivamente. La tabla del visor compara los tres métodos de longitud libre con la mediana de cinco ejecuciones sobre las mismas entradas y sin registrar pasos.

## Clasificación y vuelta teórica

En distancia fija, **Intercambiar vueltas** invierte la pareja y conserva el ancho. **Ver clasificación** ordena todas las vueltas en los mismos dos puntos de la ventana ganadora. Para cada vuelta resta el tiempo de inicio al de fin. Buscar solo la más rápida cuesta O(m). Ordenarlas cuesta O(m log m) y guardar la tabla, O(m). Los empates favorecen al menor número de vuelta.

**Vuelta teórica** divide el recorrido en tres tercios con los cortes `0`, `n // 3`, `(2 * n) // 3` y `n`. En Jerez son 145 segmentos por tercio. Se recorre la lista de vueltas una vez por tercio y se conserva el mínimo. Una cuarta búsqueda obtiene la mejor vuelta real, restando también su tiempo inicial. La diferencia entre la mejor real y la suma de mínimos es la mejora teórica. Son tercios del recorrido reconstruido. La velocidad al salir de cada tramo condiciona la entrada al siguiente.

Al generar el visor, Python reutiliza las ventanas ganadoras ya calculadas para cada pareja y ancho. Prepara una clasificación por intervalo distinto y una vuelta teórica por sesión. Para `u` intervalos distintos, estos dos pasos añaden O(u m log m + m) tiempo a los cálculos de los modos originales. El navegador selecciona y muestra estos resultados precalculados.

## De dónde salen los datos

`jerez.csv` contiene 436 puntos de paso con coordenadas GPS locales en metros y tiempos acumulados para las vueltas 2 a 8. La trayectoria de la vuelta 2 sirve como eje común, aunque se cambie la referencia temporal. Mide unos 4.349 m en la proyección local empleada. Se dividió en 435 segmentos de unos 10 m. En la sesión original se reservaron las vueltas 1 y 9 por cobertura GPS incompleta. Se interpoló el tiempo de paso por líneas transversales al recorrido entre muestras GPS próximas, se usaron las marcas de vuelta en meta y se redondeó al milisegundo.

Las distancias son aproximadas y los parciales carecen de cotejo con Race Studio. La interpolación y el GPS limitan la precisión. La zona recurrente depende de la referencia y el análisis localiza diferencias temporales sin atribuirles una causa. Antes de publicar el material, queda por confirmar el permiso para compartir los datos derivados de esta sesión.

La [memoria en PDF](RaceTrace_memoria.pdf) explica la elección de cada método, sus costes y los resultados de control.
