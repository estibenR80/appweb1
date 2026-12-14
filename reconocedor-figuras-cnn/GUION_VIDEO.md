# Guion del video (máximo 2 minutos) — YouTube con enlace oculto

> Objetivo del video (según la guía): mostrar el prototipo semifuncional **en uso**, destacando la **arquitectura**, el **rendimiento** y las **técnicas de regularización** empleadas.

**Recomendación de grabación:** usa una herramienta gratuita de captura de pantalla (OBS Studio, Loom o la grabadora de Windows/Mac). Ten a la vista la ejecución de la CNN y la curva de aprendizaje `curva_aprendizaje_cnn.svg`. Al subir a YouTube, elige visibilidad **"Oculto / No listado"**.

---

### Minuto 0:00 – 0:20 | Presentación (≈20 s)
> "Hola, soy Estibin Rodríguez. Presento el proyecto de la Semana 8 del curso Sistemas Expertos: un prototipo de **red neuronal convolucional (CNN)** que reconoce **figuras geométricas planas** —círculo, cuadrado, triángulo, rectángulo y cruz— a partir de imágenes de 16 por 16 píxeles."

*(En pantalla: la portada del documento o los ejemplos de las figuras.)*

### Minuto 0:20 – 0:55 | Arquitectura (≈35 s)
> "Elegí una **red convolucional** porque es el estándar moderno para imágenes: en lugar de ver los píxeles sueltos, aprende **filtros** que detectan bordes, esquinas y curvas. La red tiene dos bloques de **convolución + pooling** (16 y 32 filtros de 3×3), seguidos de una capa densa de 64 neuronas con **ReLU**, y termina en una capa **Softmax** de 5 salidas, una por figura."

*(En pantalla: el diagrama `Conv → Pool → Conv → Pool → Dense → Softmax` o el código de `cnn_keras_colab.py`.)*

### Minuto 0:55 – 1:20 | Prototipo en uso (≈25 s)
> "Lo ejecuto en vivo. El script genera las imágenes, las divide en entrenamiento y prueba, y entrena la CNN. Observen cómo la **pérdida baja** y la **exactitud sube** época tras época."

*(En pantalla: la terminal corriendo la CNN mostrando las líneas de cada época.)*

### Minuto 1:20 – 1:45 | Rendimiento y regularización (≈25 s)
> "El modelo alcanza alrededor del **92 % de exactitud** sobre datos nunca vistos. Para evitar el **sobreajuste** usé varias técnicas de regularización: **Dropout**, **Batch Normalization** y **aumento de datos** con rotaciones y desplazamientos. Aquí están la matriz de confusión y la curva de aprendizaje."

*(En pantalla: la matriz de confusión y el `curva_aprendizaje_cnn.svg`.)*

### Minuto 1:45 – 2:00 | Cierre (≈15 s)
> "En resumen, logré un prototipo funcional y preciso con un enfoque moderno. La arquitectura es extensible a más figuras o a imágenes reales dibujadas a mano. Gracias."

*(En pantalla: la tabla de resultados o las conclusiones.)*

---

**Consejo:** ensaya una vez para ajustarte a los 2 minutos. Si te excedes, recorta la presentación inicial y el cierre, que son las partes más comprimibles.
