# RaceTrace · Jerez

RaceTrace localiza dónde cambia la ventaja entre vueltas de una sesión real de Jerez. El visor abre en V3 frente a V2 y compara ventanas de unos 300 m. **Ver cómo se calcula** reproduce los estados guardados por los algoritmos Python.

## Abrir y regenerar en Windows

Abre `proyecto/RaceTrace.html` con doble clic. Para trabajar con Python 3.9 o posterior, ejecuta estos comandos en PowerShell desde la raíz del repositorio en VS Code.

```powershell
Set-Location .\proyecto
python .\racetrace.py
python .\comprobar.py
python .\generar.py
Start-Process .\RaceTrace.html
```

Si el lanzador de Windows detecta tu instalación, también puedes usar `py -3` en lugar de `python`. La primera orden de Python muestra el caso de control. La segunda ejecuta las pruebas y mide la búsqueda libre. La tercera genera el HTML autónomo desde el CSV, el programa y la plantilla. Para abrir el HTML ya generado basta un navegador. Todo funciona localmente, sin paquetes adicionales ni servidor.

Si el lanzador no detecta una instalación de Python 3.12 por usuario, puedes usar su ruta directamente. Sustituye `generar.py` por el script que quieras ejecutar.

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" .\generar.py
```

## Ejecutar y depurar por separado

Desde `proyecto/`, ejecuta el archivo cuyo cálculo quieras seguir.

```powershell
python .\datos.py
python .\fuerza_bruta.py
python .\kadane.py
python .\ventana_deslizante.py
python .\divide_y_venceras.py
python .\zona_recurrente.py
```

Los cuatro métodos de tramos usan `d[67:73]` de V3 frente a V2 y devuelven índices relativos a esa lista de seis segmentos. La ventana usa `k = 2`. La demostración de zona recurrente usa la vuelta completa, las seis vueltas frente a V2 y `k = 30`.

Para empezar con el depurador de VS Code, abre `datos.py`, pon un punto de interrupción en `cambio = delta[i + 1] - delta[i]` y ejecuta el **Archivo de Python actual**. Añade la condición `i == 67` al punto de interrupción para parar en el primer segmento del ejemplo. Pulsa **F10** para ejecutar la línea y revisa `delta`, `i` y `cambio` en Variables.

## Las tres preguntas

En cada punto, `D[i] = tiempo_analizada[i] − tiempo_referencia[i]`. Un valor positivo indica retraso. El array de parciales es `d[i] = D[i+1] − D[i]`. La pérdida entre A y B es `D[B] − D[A]`, equivalente a sumar `d[A:B]`. Los intervalos son no vacíos y se recorren de meta a meta. Ante empate gana el inicio más temprano y después el fin más temprano.

| Pregunta | Cálculo en Python | Tiempo y memoria auxiliar |
|---|---|---|
| ¿Dónde pierdo más? | Fuerza bruta prolonga cada inicio. Divide y vencerás combina el mejor tramo izquierdo, derecho o cruzado. Kadane guarda la mejor suma que termina en el segmento actual. | O(n²) y O(1), O(n log n) y O(log n), O(n) y O(1), respectivamente. |
| ¿Qué distancia reviso? | Ventana deslizante. Al avanzar, resta el segmento que sale y añade el que entra. | O(n) y O(1). |
| ¿Se repite? | Compara las seis vueltas con la referencia en cada ventana común. Ordena sus pérdidas y selecciona la mayor mediana. | O((n − k + 1)m log m) y O(m). |

`n` es el número de segmentos, `k` el ancho de ventana y `m` el número de vueltas comparadas. Kadane y la ventana deslizante guardan pasos opcionales para la pizarra. Ese registro usa O(n) y O(n − k + 1) espacio, respectivamente. La tabla del visor compara los tres métodos de longitud libre con la mediana de cinco ejecuciones sobre las mismas entradas y sin registrar pasos.

## De dónde salen los datos

`jerez.csv` contiene 436 puntos de paso con coordenadas GPS locales en metros y tiempos acumulados para las vueltas 2 a 8. La trayectoria de la vuelta 2 sirve como eje común, aunque se cambie la referencia temporal. Mide unos 4.349 m en la proyección local empleada. Se dividió en 435 segmentos de unos 10 m. En la sesión original se reservaron las vueltas 1 y 9 por cobertura GPS incompleta. Se interpoló el tiempo de paso por líneas transversales al recorrido entre muestras GPS próximas, se usaron las marcas de vuelta en meta y se redondeó al milisegundo.

Las distancias son aproximadas y los parciales carecen de cotejo con Race Studio. La interpolación y el GPS limitan la precisión. La zona recurrente depende de la referencia y el análisis localiza diferencias temporales sin atribuirles una causa. Antes de publicar el material, queda por confirmar el permiso para compartir los datos derivados de esta sesión.

## Archivos

```text
proyecto/
├── racetrace.py             Programa principal
├── datos.py                 Lectura del CSV y diferencias por segmento
├── fuerza_bruta.py          Búsqueda exhaustiva de un tramo libre
├── kadane.py                Tramo libre en una pasada
├── ventana_deslizante.py    Mejor tramo de longitud fija
├── divide_y_venceras.py     Tramo libre por mitades y cruce
├── zona_recurrente.py       Mayor mediana de pérdidas en una ventana
├── comprobar.py             Pruebas y comparación de tiempos
├── generar.py               Generación del visor con datos y código Python
├── jerez.csv                Datos de la sesión
├── visor.html               Plantilla del visor
├── RaceTrace.html           Visor generado
├── RaceTrace_memoria.pdf    Memoria de la práctica
├── Jerez.png                Imagen de referencia
└── README.md                Esta guía
```
