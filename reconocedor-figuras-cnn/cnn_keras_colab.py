"""
cnn_keras_colab.py
------------------
Red Neuronal CONVOLUCIONAL (CNN) en TensorFlow/Keras para reconocer figuras
geométricas planas. Es el enfoque moderno y estándar para visión por
computador: a diferencia de un MLP, la CNN aprende filtros que detectan
bordes, esquinas y curvas, respetando la estructura espacial de la imagen.

COMO EJECUTAR EN GOOGLE COLAB (recomendado para grabar el video):
    1. Entra a https://colab.research.google.com y crea un cuaderno nuevo.
    2. Sube el archivo 'dataset.py' de este proyecto.
    3. Pega este archivo en una celda y ejecútalo. No requiere instalar nada
       (Colab ya trae TensorFlow).

Arquitectura (CNN):
    Entrada 16x16x1
      -> Conv2D(16, 3x3, ReLU) -> MaxPooling2D(2x2)
      -> Conv2D(32, 3x3, ReLU) -> MaxPooling2D(2x2)
      -> Flatten -> Dense(64, ReLU) -> Dropout(0.3)
      -> Dense(5, Softmax)

Técnicas de regularización:
    - Dropout (0.3) en la capa densa.
    - BatchNormalization tras cada convolución (estabiliza y regulariza).
    - Data augmentation (rotaciones/zoom/desplazamiento) sobre las imágenes.
    - EarlyStopping sobre la métrica de validación.

Autor: Proyecto Semana 8 - Sistemas Expertos (UNIMINUTO)
"""

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

from dataset import generate_dataset_2d, CLASSES, NUM_CLASSES, GRID


def cargar_datos(n_por_clase=300, test_ratio=0.2, seed=42):
    """Genera el dataset de figuras en formato imagen (N, 16, 16, 1)."""
    X, Y = generate_dataset_2d(n_por_clase, seed=seed)
    X = np.array(X, dtype="float32")              # (N, 16, 16)
    X = np.expand_dims(X, axis=-1)                # (N, 16, 16, 1) -> 1 canal
    Y = np.array(Y, dtype="int32")

    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(X))
    X, Y = X[idx], Y[idx]
    corte = int(len(X) * (1 - test_ratio))
    return X[:corte], Y[:corte], X[corte:], Y[corte:]


def construir_cnn():
    """Define la arquitectura de la red convolucional."""
    modelo = keras.Sequential([
        keras.Input(shape=(GRID, GRID, 1)),

        # --- Aumento de datos (solo activo en entrenamiento) ---
        layers.RandomRotation(0.08),
        layers.RandomTranslation(0.1, 0.1),
        layers.RandomZoom(0.1),

        # --- Bloque convolucional 1 ---
        layers.Conv2D(16, (3, 3), padding="same", activation="relu"),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),          # 16x16 -> 8x8

        # --- Bloque convolucional 2 ---
        layers.Conv2D(32, (3, 3), padding="same", activation="relu"),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),          # 8x8 -> 4x4

        # --- Clasificador ---
        layers.Flatten(),
        layers.Dense(64, activation="relu"),
        layers.Dropout(0.3),                  # Regularización
        layers.Dense(NUM_CLASSES, activation="softmax"),
    ])

    modelo.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return modelo


def main():
    Xtr, Ytr, Xte, Yte = cargar_datos()
    print(f"Entrenamiento: {Xtr.shape} | Prueba: {Xte.shape}")

    modelo = construir_cnn()
    modelo.summary()

    es = keras.callbacks.EarlyStopping(
        monitor="val_accuracy", patience=8, restore_best_weights=True)

    modelo.fit(
        Xtr, Ytr,
        validation_split=0.2,
        epochs=40,
        batch_size=32,
        callbacks=[es],
        verbose=2,
    )

    perdida, acc = modelo.evaluate(Xte, Yte, verbose=0)
    print(f"\nExactitud en el conjunto de prueba: {acc:.4f}")

    pred = np.argmax(modelo.predict(Xte, verbose=0), axis=1)
    cm = tf.math.confusion_matrix(Yte, pred, num_classes=NUM_CLASSES).numpy()
    print("\nMatriz de confusion (filas=real, columnas=prediccion):")
    print("        " + " ".join(f"{c[:5]:>6}" for c in CLASSES))
    for i, fila in enumerate(cm):
        print(f"{CLASSES[i][:7]:>7} " + " ".join(f"{v:>6}" for v in fila))

    modelo.save("cnn_figuras.keras")
    print("\nModelo guardado en 'cnn_figuras.keras'.")


if __name__ == "__main__":
    main()
