# Advent of Code 2026

Mis soluciones a los puzzles de [Advent of Code 2026](https://adventofcode.com/2026), escritas en Python.

## Progreso

| Día | Puzzle               | ⭐ 1 | ⭐ 2 |
| --- | -------------------- | :--: | :--: |
| 1   | Dusty Shed           |  ✅  |  ✅  |
| 2   | Fulminating Farmland |  ✅  |  ✅  |
| 3   | Foggy Forest         |  ✅  |  ✅  |
| 4   | Perilous Pier        |  ✅  |  ✅  |
| 5   | Rhythmic Factory     |  🚧  |      |

## Estructura

Cada día tiene una carpeta, y dentro una subcarpeta por cada estrella (parte del puzzle):

```
day_N/
├── star_1/
│   ├── subject.txt    # enunciado de la parte 1
│   ├── test.txt       # entrada de ejemplo del enunciado
│   ├── input.txt      # entrada personal del puzzle
│   └── solution.py    # solución
└── star_2/
    └── ...            # misma estructura para la parte 2
```

## Requisitos

- Python **3.10 o superior** (algunas soluciones usan `match`/`case`).
- Sin dependencias externas: solo la biblioteca estándar.

## Uso

Cada solución recibe como argumento la ruta del archivo de entrada y escribe el resultado por la salida estándar:

```bash
python3 day_1/star_1/solution.py day_1/star_1/test.txt    # comprobar con el ejemplo
python3 day_1/star_1/solution.py day_1/star_1/input.txt   # resolver con la entrada real
```

Lo habitual es ejecutar primero con `test.txt` y comparar con el resultado de ejemplo que da el enunciado antes de probar con `input.txt`.
