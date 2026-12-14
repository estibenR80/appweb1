"""
cnn_desde_cero.py
-----------------
Red Neuronal CONVOLUCIONAL (CNN) implementada DESDE CERO con la biblioteca
estándar de Python (solo 'math' y 'random'). Su objetivo es doble:

  1. Permitir ejecutar realmente una CNN en este entorno (sin TensorFlow) y
     obtener métricas verificables para el informe.
  2. Evidenciar la mecánica interna de la convolución, el pooling y la
     retropropagación a través de esas capas.

Es una versión compacta y equivalente en espíritu a la CNN de Keras
(cnn_keras_colab.py), con menos canales para que entrene en tiempo razonable.

Arquitectura:
    Entrada 16x16
      -> Conv2D (C filtros 3x3, ReLU)           -> 14x14xC
      -> MaxPooling 2x2                          -> 7x7xC
      -> Flatten (7*7*C)
      -> Dense (ReLU) -> Dropout
      -> Dense (Softmax, 5 clases)

Autor: Proyecto Semana 8 - Sistemas Expertos (UNIMINUTO)
"""

import math
import random
import time

from dataset import generate_dataset_2d, CLASSES, NUM_CLASSES, GRID

# ---------------------------------------------------------------------------
# Hiperparámetros
# ---------------------------------------------------------------------------
N_FILTROS = 6          # número de filtros convolucionales
K = 3                  # tamaño del kernel (3x3)
CONV_OUT = GRID - K + 1  # 16 - 3 + 1 = 14
POOL_OUT = CONV_OUT // 2  # 14 // 2 = 7
FLAT = POOL_OUT * POOL_OUT * N_FILTROS  # 7*7*6 = 294
DENSE = 48             # neuronas de la capa densa oculta
DROPOUT = 0.25
LR = 0.02
L2 = 1e-4


def _softmax(v):
    m = max(v)
    exps = [math.exp(x - m) for x in v]
    s = sum(exps)
    return [e / s for e in exps]


class CNN:
    """CNN compacta con una capa convolucional, pooling y clasificador denso."""

    def __init__(self, seed=7):
        self.rng = random.Random(seed)

        # Filtros convolucionales: N_FILTROS kernels de K x K.
        std_f = math.sqrt(2.0 / (K * K))
        self.filtros = [[[self.rng.gauss(0, std_f) for _ in range(K)]
                         for _ in range(K)] for _ in range(N_FILTROS)]
        self.bias_conv = [0.0] * N_FILTROS

        # Capa densa oculta (FLAT -> DENSE) con inicialización He.
        std_w1 = math.sqrt(2.0 / FLAT)
        self.W1 = [[self.rng.gauss(0, std_w1) for _ in range(FLAT)]
                   for _ in range(DENSE)]
        self.b1 = [0.0] * DENSE

        # Capa de salida (DENSE -> NUM_CLASSES).
        std_w2 = math.sqrt(2.0 / DENSE)
        self.W2 = [[self.rng.gauss(0, std_w2) for _ in range(DENSE)]
                   for _ in range(NUM_CLASSES)]
        self.b2 = [0.0] * NUM_CLASSES

    # ------------------------------------------------------------------
    # Propagación hacia adelante
    # ------------------------------------------------------------------
    def forward(self, img, training=False):
        # --- Convolución + ReLU ---
        # conv[f][i][j] = suma de img[i+a][j+b]*filtro[f][a][b] + bias
        conv = [[[0.0] * CONV_OUT for _ in range(CONV_OUT)]
                for _ in range(N_FILTROS)]
        for f in range(N_FILTROS):
            filtro = self.filtros[f]
            bf = self.bias_conv[f]
            for i in range(CONV_OUT):
                for j in range(CONV_OUT):
                    s = bf
                    for a in range(K):
                        ia = img[i + a]
                        fa = filtro[a]
                        for b in range(K):
                            s += ia[j + b] * fa[b]
                    conv[f][i][j] = s if s > 0.0 else 0.0  # ReLU

        # --- MaxPooling 2x2 (guardando el índice del máximo para backprop) ---
        pooled = [[[0.0] * POOL_OUT for _ in range(POOL_OUT)]
                  for _ in range(N_FILTROS)]
        argmax = [[[None] * POOL_OUT for _ in range(POOL_OUT)]
                  for _ in range(N_FILTROS)]
        for f in range(N_FILTROS):
            for i in range(POOL_OUT):
                for j in range(POOL_OUT):
                    best = -1e30
                    bi = bj = 0
                    for di in range(2):
                        for dj in range(2):
                            val = conv[f][2 * i + di][2 * j + dj]
                            if val > best:
                                best = val
                                bi, bj = 2 * i + di, 2 * j + dj
                    pooled[f][i][j] = best
                    argmax[f][i][j] = (bi, bj)

        # --- Flatten ---
        flat = [pooled[f][i][j]
                for f in range(N_FILTROS)
                for i in range(POOL_OUT)
                for j in range(POOL_OUT)]

        # --- Capa densa + ReLU + Dropout ---
        z1 = [sum(self.W1[h][k] * flat[k] for k in range(FLAT)) + self.b1[h]
              for h in range(DENSE)]
        a1 = [x if x > 0 else 0.0 for x in z1]
        if training and DROPOUT > 0:
            mask = [0.0 if self.rng.random() < DROPOUT else 1.0 for _ in a1]
            a1 = [v * m / (1 - DROPOUT) for v, m in zip(a1, mask)]
        else:
            mask = None

        # --- Salida + Softmax ---
        z2 = [sum(self.W2[o][h] * a1[h] for h in range(DENSE)) + self.b2[o]
              for o in range(NUM_CLASSES)]
        out = _softmax(z2)

        cache = (img, conv, argmax, flat, z1, a1, mask, out)
        return out, cache

    def predict(self, img):
        out, _ = self.forward(img, training=False)
        return out.index(max(out))

    # ------------------------------------------------------------------
    # Retropropagación sobre un mini-lote
    # ------------------------------------------------------------------
    def train_batch(self, batch):
        n = len(batch)
        # Acumuladores de gradientes
        gF = [[[0.0] * K for _ in range(K)] for _ in range(N_FILTROS)]
        gbc = [0.0] * N_FILTROS
        gW1 = [[0.0] * FLAT for _ in range(DENSE)]
        gb1 = [0.0] * DENSE
        gW2 = [[0.0] * DENSE for _ in range(NUM_CLASSES)]
        gb2 = [0.0] * NUM_CLASSES
        loss = 0.0

        for img, y in batch:
            out, cache = self.forward(img, training=True)
            _, conv, argmax, flat, z1, a1, mask, _ = cache
            loss += -math.log(max(out[y], 1e-12))

            # Gradiente en la salida (softmax + cross-entropy)
            dz2 = list(out)
            dz2[y] -= 1.0
            for o in range(NUM_CLASSES):
                gb2[o] += dz2[o]
                W2o = self.W2[o]
                for h in range(DENSE):
                    gW2[o][h] += dz2[o] * a1[h]

            # Retropropagar a la capa densa
            da1 = [sum(self.W2[o][h] * dz2[o] for o in range(NUM_CLASSES))
                   for h in range(DENSE)]
            if mask is not None:
                da1 = [d * (m / (1 - DROPOUT)) for d, m in zip(da1, mask)]
            dz1 = [da1[h] if z1[h] > 0 else 0.0 for h in range(DENSE)]

            dflat = [0.0] * FLAT
            for h in range(DENSE):
                gb1[h] += dz1[h]
                W1h = self.W1[h]
                dz1h = dz1[h]
                for k in range(FLAT):
                    gW1[h][k] += dz1h * flat[k]
                    dflat[k] += W1h[k] * dz1h

            # Desaplanar el gradiente hacia el mapa 'pooled'
            # y propagarlo solo al píxel que fue máximo (backprop de MaxPool).
            idx = 0
            for f in range(N_FILTROS):
                for i in range(POOL_OUT):
                    for j in range(POOL_OUT):
                        grad = dflat[idx]
                        idx += 1
                        bi, bj = argmax[f][i][j]
                        # ReLU ya aplicada en forward: conv>0 en el máximo
                        if conv[f][bi][bj] > 0.0 and grad != 0.0:
                            # Gradiente respecto a filtros y bias de conv
                            gbc[f] += grad
                            for a in range(K):
                                row = img[bi + a]
                                for b in range(K):
                                    gF[f][a][b] += grad * row[bj + b]

        self._update(gF, gbc, gW1, gb1, gW2, gb2, n)
        return loss / n

    def _update(self, gF, gbc, gW1, gb1, gW2, gb2, n):
        # Filtros convolucionales
        for f in range(N_FILTROS):
            self.bias_conv[f] -= LR * (gbc[f] / n)
            for a in range(K):
                for b in range(K):
                    grad = gF[f][a][b] / n + L2 * self.filtros[f][a][b]
                    self.filtros[f][a][b] -= LR * grad
        # Densa oculta
        for h in range(DENSE):
            self.b1[h] -= LR * (gb1[h] / n)
            W1h, gW1h = self.W1[h], gW1[h]
            for k in range(FLAT):
                W1h[k] -= LR * (gW1h[k] / n + L2 * W1h[k])
        # Salida
        for o in range(NUM_CLASSES):
            self.b2[o] -= LR * (gb2[o] / n)
            W2o, gW2o = self.W2[o], gW2[o]
            for h in range(DENSE):
                W2o[h] -= LR * (gW2o[h] / n + L2 * W2o[h])


# ---------------------------------------------------------------------------
# Entrenamiento y evaluación
# ---------------------------------------------------------------------------
def exactitud(red, datos):
    aciertos = sum(1 for img, y in datos if red.predict(img) == y)
    return aciertos / len(datos)


def matriz_confusion(red, datos):
    M = [[0] * NUM_CLASSES for _ in range(NUM_CLASSES)]
    for img, y in datos:
        M[y][red.predict(img)] += 1
    return M


def imprimir_matriz(M):
    cab = "real\\pred | " + " ".join(f"{c[:4]:>5}" for c in CLASSES)
    lineas = [cab, "-" * len(cab)]
    for i, fila in enumerate(M):
        lineas.append(f"{CLASSES[i][:8]:>9} | " +
                      " ".join(f"{v:>5}" for v in fila))
    return "\n".join(lineas)


def main():
    t0 = time.time()
    print("=" * 62)
    print(" CNN DESDE CERO - RECONOCIMIENTO DE FIGURAS GEOMETRICAS PLANAS")
    print("=" * 62)

    N_POR_CLASE = 160
    print(f"\n[1] Dataset: {N_POR_CLASE} x {NUM_CLASSES} = "
          f"{N_POR_CLASE*NUM_CLASSES} imagenes de {GRID}x{GRID}.")
    X, Y = generate_dataset_2d(N_POR_CLASE, seed=42)
    datos = list(zip(X, Y))
    rng = random.Random(123)
    rng.shuffle(datos)
    corte = int(len(datos) * 0.8)
    train, test = datos[:corte], datos[corte:]
    print(f"[2] Division -> entrenamiento: {len(train)} | prueba: {len(test)}")

    red = CNN(seed=7)
    print(f"[3] Arquitectura CNN: 16x16 -> Conv({N_FILTROS}x3x3,ReLU) -> "
          f"MaxPool2x2 -> Flatten({FLAT}) -> Dense({DENSE},ReLU) -> "
          f"Dropout({DROPOUT}) -> Softmax(5)")
    print(f"    Regularizacion: Dropout={DROPOUT}, L2={L2}")

    EPOCAS = 15
    BATCH = 16
    print(f"[4] Entrenando {EPOCAS} epocas (batch={BATCH})...\n")
    historial = []
    mejor = 0.0
    for epoca in range(1, EPOCAS + 1):
        rng.shuffle(train)
        perdida = 0.0
        nb = 0
        for b in range(0, len(train), BATCH):
            perdida += red.train_batch(train[b:b + BATCH])
            nb += 1
        perdida /= nb
        atr = exactitud(red, train)
        ate = exactitud(red, test)
        mejor = max(mejor, ate)
        historial.append((epoca, perdida, atr, ate))
        print(f"  Epoca {epoca:>2}/{EPOCAS} | perdida={perdida:.4f} | "
              f"acc_train={atr:.3f} | acc_test={ate:.3f}")

    M = matriz_confusion(red, test)
    print("\n" + "=" * 62)
    print(" RESULTADOS FINALES (CNN)")
    print("=" * 62)
    print(f"Exactitud entrenamiento : {exactitud(red, train):.4f}")
    print(f"Exactitud prueba (test) : {exactitud(red, test):.4f}")
    print(f"Mejor exactitud prueba  : {mejor:.4f}")
    print("\nMatriz de confusion (prueba):")
    print(imprimir_matriz(M))

    with open("resultados_cnn.txt", "w", encoding="utf-8") as f:
        f.write("RESULTADOS CNN (desde cero)\n")
        f.write("=" * 40 + "\n")
        f.write(f"Arquitectura: 16x16 -> Conv({N_FILTROS}x3x3,ReLU) -> "
                f"MaxPool2x2 -> Flatten({FLAT}) -> Dense({DENSE}) -> "
                f"Dropout({DROPOUT}) -> Softmax(5)\n")
        f.write(f"Muestras: {len(datos)} (train={len(train)}, "
                f"test={len(test)})\n")
        f.write(f"Epocas: {EPOCAS}, batch={BATCH}, lr={LR}\n\n")
        f.write(f"Exactitud prueba      : {exactitud(red, test):.4f}\n")
        f.write(f"Mejor exactitud prueba: {mejor:.4f}\n\n")
        f.write("Historial (epoca, perdida, acc_train, acc_test):\n")
        for e, p, atr, ate in historial:
            f.write(f"  {e}\t{p:.4f}\t{atr:.4f}\t{ate:.4f}\n")
        f.write("\nMatriz de confusion (prueba):\n")
        f.write(imprimir_matriz(M) + "\n")

    print(f"\nTiempo total: {time.time()-t0:.1f} s")
    print("Metricas guardadas en 'resultados_cnn.txt'.")


if __name__ == "__main__":
    main()
