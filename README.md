# Juego del Ahorcado

Avance del Paso 1 de Lógica de Programación. En la consola, el jugador intenta adivinar una palabra secreta antes de acumular seis errores.

## Entorno de desarrollo

- Python 3 y una terminal. El programa usa únicamente la biblioteca estándar.
- Editor de código. Por ejemplo, Visual Studio Code o IDLE.
- Git para el control de versiones y GitHub para alojar el proyecto.

Desde la carpeta del proyecto, comprueba Python y ejecuta el juego en Windows.

```powershell
python --version
python main.py
```

Si tu instalación usa el lanzador de Windows, ejecuta `py -3 main.py`.

## Estructura del código

| Capa | Archivo | Responsabilidad |
| --- | --- | --- |
| Presentación | [main.py](main.py) | Inicia la partida, recibe letras y muestra el tablero, las vidas y el resultado. |
| Lógica del juego | [juego.py](juego.py) | Valida las letras, registra los intentos y determina si la partida terminó. |
| Datos | [palabras.py](palabras.py) | Contiene el banco del que se elige una palabra al azar. |

## Reglas del avance

- Se admiten las letras de la A a la Z y la Ñ en mayúscula o minúscula. El banco usa palabras sin tildes.
- Una letra correcta revela todas sus apariciones. Una letra válida, nueva y ausente de la palabra consume una vida.
- Las entradas inválidas y las letras repetidas dejan las vidas intactas.
- La partida se gana al descubrir todas las letras. Se pierde al llegar a cero vidas y se muestra la palabra secreta.

## Diagramas de flujo

Los [diagramas del Paso 1](docs/diagramas-de-flujo.md) muestran el ciclo de la partida y el procesamiento de una letra. La página incluye una descripción textual de ambos recorridos.

## Guion para el video explicativo

| Tiempo aproximado | Qué mostrar y explicar |
| --- | --- |
| 0:00–0:35 | Abre el repositorio en GitHub. Muestra el nombre, la rama principal, el README y la carpeta `docs`. En la terminal, muestra `python --version`. |
| 0:35–1:15 | Abre `main.py`, `juego.py` y `palabras.py`. Explica cómo se elige la palabra y dónde se controlan las seis vidas. |
| 1:15–2:05 | Ejecuta `python main.py`. Ingresa `1` para mostrar la validación y `Z` para mostrar el descuento de una vida. Repite `z` y comprueba que las vidas se mantienen. Después, prueba vocales hasta revelar alguna letra. |
| 2:05–2:50 | Abre los diagramas. Relaciona el ciclo de la partida con `main()` y las decisiones sobre cada letra con `Partida.intentar()`. Muestra dónde se comprueban las condiciones de victoria y derrota. |

Para mostrar el final por derrota en la misma partida de la demostración, completa seis errores con `Z`, `X`, `W`, `K`, `Q` y `Y`. Esas letras están ausentes de todas las palabras del banco actual.
