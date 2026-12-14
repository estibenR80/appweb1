# Reconocedor de Figuras Geométricas Planas — Red Neuronal Convolucional (CNN)

Prototipo semifuncional del proyecto de la **Semana 8** del curso **Sistemas Expertos** (UNIMINUTO).
Clasifica cinco figuras geométricas planas: **círculo, cuadrado, triángulo, rectángulo y cruz** usando una **red neuronal convolucional (CNN)**, el enfoque moderno y estándar para visión por computador.

## Contenido del proyecto

| Archivo | Descripción |
|---|---|
| `dataset.py` | Genera imágenes sintéticas de figuras (16×16 px) con variaciones aleatorias. Entrega las imágenes en 2D para la CNN. Sin librerías externas. |
| `cnn_keras_colab.py` | **CNN moderna en TensorFlow/Keras** (Conv2D + MaxPooling + BatchNorm + Dropout + aumento de datos). Para ejecutar en Google Colab. Es el modelo principal y el que se muestra en el video. |
| `cnn_desde_cero.py` | CNN equivalente implementada **desde cero** en Python puro (convolución, pooling y retropropagación). Es la que se ejecuta aquí para obtener métricas reales. |
| `graficar.py` | Genera la curva de aprendizaje en formato SVG. |
| `generar_docx.py` | Genera el documento Word del informe. |
| `Proyecto_Semana8_CNN_Figuras.docx` | **Informe técnico final** (entregable). |
| `GUION_VIDEO.md` | Guion del video de máximo 2 minutos. |
| `resultados_cnn.txt` | Métricas de la última ejecución. |
| `curva_aprendizaje_cnn.svg` | Gráfica de la curva de aprendizaje. |

## Cómo ejecutar

### CNN moderna (Keras) — para el video, en Google Colab
Sube `dataset.py` y `cnn_keras_colab.py` a un cuaderno de Colab y ejecuta:
```bash
python3 cnn_keras_colab.py
```

### CNN desde cero (Python puro) — no requiere instalar nada
```bash
python3 cnn_desde_cero.py   # entrena y evalúa
python3 graficar.py         # genera la gráfica SVG
python3 generar_docx.py     # regenera el informe Word
```

## Resultados obtenidos (CNN desde cero, ejecución real)

- Arquitectura: `16×16 → Conv(6×3×3, ReLU) → MaxPool 2×2 → Flatten → Dense(48, ReLU) → Dropout(0.25) → Softmax(5)`
- Regularización: Dropout 0.25, L2 = 1e-4
- **Exactitud en prueba: ≈ 91.3 %** (mejor época 91.9 %)
- La versión Keras (más filtros + aumento de datos) suele alcanzar valores aún más altos.
