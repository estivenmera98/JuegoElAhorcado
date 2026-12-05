# Diagramas de flujo del Juego del Ahorcado

## 1. Ciclo de la partida

Corresponde a `main()` en [main.py](../main.py). La partida elige una palabra, muestra el tablero y repite los turnos mientras haya vidas y queden letras ocultas.

```mermaid
flowchart TD
    A(["Inicio"]) --> B["Elegir una palabra al azar e iniciar con seis vidas"]
    B --> C{"¿Se completó la palabra?"}
    C -->|Sí| H["Mostrar tablero final y mensaje de victoria"]
    C -->|No| D{"¿Quedan vidas?"}
    D -->|No| I["Mostrar tablero final, derrota y palabra secreta"]
    D -->|Sí| E["Mostrar tablero, vidas y letras usadas"]
    E --> F["Solicitar una letra"]
    F --> G["Procesar la letra y mostrar el mensaje del turno"]
    G --> C
    H --> J(["Fin"])
    I --> J
```

## 2. Procesamiento de una letra

Corresponde a `Partida.intentar()` en [juego.py](../juego.py). El sistema valida la entrada y comprueba si ya se usó. Las letras nuevas se registran. Un acierto cambia el tablero y un fallo consume una vida.

```mermaid
flowchart TD
    A(["Recibir entrada"]) --> B["Quitar espacios al inicio y al final y convertir a mayúscula"]
    B --> C{"¿Es una sola letra de la A a la Z o Ñ?"}
    C -->|No| D["Indicar entrada inválida y conservar las vidas"]
    C -->|Sí| E{"¿Ya se usó esa letra?"}
    E -->|Sí| F["Indicar letra repetida y conservar las vidas"]
    E -->|No| G["Registrar la letra"]
    G --> H{"¿La letra aparece en la palabra?"}
    H -->|Sí| I["Revelar todas sus apariciones e indicar acierto"]
    H -->|No| J["Descontar una vida e indicar fallo"]
    D --> K(["Volver al ciclo de la partida"])
    F --> K
    I --> K
    J --> K
```
