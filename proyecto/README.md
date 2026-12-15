# RaceTrace · Jerez

Analiza dónde cambia la ventaja entre vueltas y consulta el cálculo paso a paso. Abre [RaceTrace.html](visor/RaceTrace.html) con doble clic para usarlo sin conexión.

En distancia fija, prueba **Intercambiar vueltas** y **Ver clasificación**. Después abre **Vuelta teórica** y pulsa **Ver cómo se calcula** para ver qué vuelta aporta cada tercio.

| Carpeta | Contenido |
|---|---|
| [Programación](programacion/) | Programa principal, algoritmos, pruebas, generador y plantilla. |
| [Información](informacion/) | [Funcionamiento](informacion/Funcionamiento.md) y [memoria en PDF](informacion/RaceTrace_memoria.pdf). |
| [Datos](datos/) | Tiempos y trayectoria de la sesión en [jerez.csv](datos/jerez.csv). |
| [Visor](visor/) | HTML listo para abrir en el navegador. |

## Comandos en Windows

Desde `proyecto`, abre PowerShell con Python 3.9 o posterior.

```powershell
python .\programacion\racetrace.py
python .\programacion\comprobar.py
python .\programacion\algoritmos\kadane.py
python .\programacion\generar.py
Start-Process .\visor\RaceTrace.html
```

Si tu instalación usa el lanzador de Windows, puedes sustituir `python` por `py -3`.
