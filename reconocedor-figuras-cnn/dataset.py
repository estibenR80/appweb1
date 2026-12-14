"""
dataset.py
----------
Generación sintética de imágenes de figuras geométricas planas en una
cuadrícula (grid) de GRID x GRID píxeles en escala de grises (0.0 a 1.0).

No requiere librerías externas: se usa solo la biblioteca estándar de Python.
Cada figura se dibuja con variaciones aleatorias de posición y tamaño para
que la red neuronal aprenda a generalizar y no a memorizar una única imagen.

Figuras soportadas (clases):
    0 -> circulo
    1 -> cuadrado
    2 -> triangulo
    3 -> rectangulo
    4 -> cruz

Autor: Proyecto Semana 8 - Sistemas Expertos (UNIMINUTO)
"""

import math
import random

GRID = 16  # Resolución de la imagen: 16 x 16 = 256 entradas.

CLASSES = ["circulo", "cuadrado", "triangulo", "rectangulo", "cruz"]
NUM_CLASSES = len(CLASSES)


def _blank():
    """Devuelve una matriz GRID x GRID inicializada en 0.0 (fondo negro)."""
    return [[0.0 for _ in range(GRID)] for _ in range(GRID)]


def _set(img, x, y, value=1.0):
    """Pinta el píxel (x, y) si está dentro de los límites de la imagen."""
    x, y = int(round(x)), int(round(y))
    if 0 <= x < GRID and 0 <= y < GRID:
        img[y][x] = value


def _draw_line(img, x0, y0, x1, y1):
    """Traza una línea entre dos puntos usando el algoritmo de Bresenham."""
    x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        _set(img, x0, y0)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def _circle(img, cx, cy, r):
    """Dibuja el contorno de un círculo de centro (cx, cy) y radio r."""
    steps = max(24, int(2 * math.pi * r))
    for i in range(steps):
        ang = 2 * math.pi * i / steps
        _set(img, cx + r * math.cos(ang), cy + r * math.sin(ang))


def _square(img, cx, cy, s):
    """Dibuja el contorno de un cuadrado de lado 2*s centrado en (cx, cy)."""
    x0, y0, x1, y1 = cx - s, cy - s, cx + s, cy + s
    _draw_line(img, x0, y0, x1, y0)
    _draw_line(img, x1, y0, x1, y1)
    _draw_line(img, x1, y1, x0, y1)
    _draw_line(img, x0, y1, x0, y0)


def _rectangle(img, cx, cy, sx, sy):
    """Dibuja el contorno de un rectángulo de semiejes sx (ancho) y sy (alto)."""
    x0, y0, x1, y1 = cx - sx, cy - sy, cx + sx, cy + sy
    _draw_line(img, x0, y0, x1, y0)
    _draw_line(img, x1, y0, x1, y1)
    _draw_line(img, x1, y1, x0, y1)
    _draw_line(img, x0, y1, x0, y0)


def _triangle(img, cx, cy, s):
    """Dibuja el contorno de un triángulo equilátero aproximado."""
    top = (cx, cy - s)
    left = (cx - s, cy + s)
    right = (cx + s, cy + s)
    _draw_line(img, top[0], top[1], left[0], left[1])
    _draw_line(img, left[0], left[1], right[0], right[1])
    _draw_line(img, right[0], right[1], top[0], top[1])


def _cross(img, cx, cy, s):
    """Dibuja una cruz (dos segmentos perpendiculares) centrada en (cx, cy)."""
    _draw_line(img, cx - s, cy, cx + s, cy)
    _draw_line(img, cx, cy - s, cx, cy + s)


def make_sample(label, rng):
    """
    Genera UNA imagen (lista de GRID*GRID flotantes) de la clase indicada,
    con pequeñas variaciones aleatorias de tamaño y posición.
    Devuelve la imagen aplanada como vector de 256 valores.
    """
    img = _blank()
    s = rng.randint(4, 6)                       # semitamaño aleatorio
    margin = s + 1
    cx = rng.randint(margin, GRID - 1 - margin)  # centro aleatorio
    cy = rng.randint(margin, GRID - 1 - margin)

    if label == 0:
        _circle(img, cx, cy, s)
    elif label == 1:
        _square(img, cx, cy, s)
    elif label == 2:
        _triangle(img, cx, cy, s)
    elif label == 3:
        # Rectángulo: semiejes distintos para diferenciarlo del cuadrado.
        sx = s
        sy = max(2, s - rng.randint(2, 3))
        if rng.random() < 0.5:
            sx, sy = sy, sx
        _rectangle(img, cx, cy, sx, sy)
    elif label == 4:
        _cross(img, cx, cy, s)
    else:
        raise ValueError(f"Etiqueta desconocida: {label}")

    # Aplanar la matriz 2D a un vector 1D de 256 entradas.
    return [img[y][x] for y in range(GRID) for x in range(GRID)]


def generate_dataset(n_per_class, seed=42):
    """
    Genera un conjunto balanceado con n_per_class ejemplos por cada clase.
    Devuelve (X, Y) donde:
        X -> lista de vectores de 256 flotantes
        Y -> lista de enteros (etiqueta de clase)
    """
    rng = random.Random(seed)
    X, Y = [], []
    for label in range(NUM_CLASSES):
        for _ in range(n_per_class):
            X.append(make_sample(label, rng))
            Y.append(label)
    # Mezclar manteniendo la correspondencia X-Y.
    combined = list(zip(X, Y))
    rng.shuffle(combined)
    X, Y = zip(*combined)
    return list(X), list(Y)


def to_2d(vector):
    """Convierte un vector de 256 valores en una matriz GRID x GRID (2D).

    Las redes convolucionales (CNN) operan sobre imágenes 2D, por lo que
    necesitan la estructura espacial original en lugar del vector aplanado.
    """
    return [[vector[y * GRID + x] for x in range(GRID)] for y in range(GRID)]


def generate_dataset_2d(n_per_class, seed=42):
    """Igual que generate_dataset pero devuelve imágenes 2D (GRID x GRID).

    Devuelve (X, Y) donde cada X[i] es una matriz GRID x GRID de flotantes.
    Pensado para alimentar una red neuronal convolucional (CNN).
    """
    X, Y = generate_dataset(n_per_class, seed=seed)
    X2d = [to_2d(v) for v in X]
    return X2d, Y


def ascii_preview(vector):
    """Devuelve una representación en texto (ASCII) de una imagen de 256 px."""
    chars = []
    for y in range(GRID):
        row = ""
        for x in range(GRID):
            row += "#" if vector[y * GRID + x] > 0.5 else "."
        chars.append(row)
    return "\n".join(chars)


if __name__ == "__main__":
    # Vista rápida de una muestra de cada figura.
    rng = random.Random(1)
    for label, name in enumerate(CLASSES):
        print(f"\n=== {name} ===")
        print(ascii_preview(make_sample(label, rng)))
