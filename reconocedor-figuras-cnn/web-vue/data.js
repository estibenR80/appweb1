/*
 * data.js
 * -------
 * Datos del ejercicio, separados de los componentes (patrón de "fuente única
 * de datos"). Todos los módulos leen de este objeto global `PROYECTO`.
 *
 * Las métricas provienen de la ejecución real de la CNN (cnn_desde_cero.py).
 */
window.PROYECTO = {
  meta: {
    curso: "Sistemas Expertos",
    actividad: "Proyecto — Semana 8",
    estudiante: "Estibin Rodríguez",
    docente: "Alexander Calderón",
    fecha: "13 de diciembre de 2026",
    institucion: "UNIMINUTO",
  },

  // Definición de los módulos (secciones navegables).
  // 'componente' guarda el NOMBRE con que se registra en app.js; el render
  // dinámico (<component :is>) lo resuelve a partir de ese nombre exacto.
  modulos: [
    { id: "problema",      titulo: "El problema",       componente: "ModProblema" },
    { id: "datos",         titulo: "Los datos",         componente: "ModDatos" },
    { id: "porque-cnn",    titulo: "¿Por qué una CNN?", componente: "ModPorQueCNN" },
    { id: "arquitectura",  titulo: "Arquitectura",      componente: "ModArquitectura" },
    { id: "entrenamiento", titulo: "Entrenamiento",     componente: "ModEntrenamiento" },
    { id: "resultados",    titulo: "Resultados",        componente: "ModResultados" },
    { id: "conclusiones",  titulo: "Conclusiones",      componente: "ModConclusiones" },
  ],

  figuras: [
    { nombre: "Círculo",    simbolo: "⬤" },
    { nombre: "Cuadrado",   simbolo: "◼" },
    { nombre: "Triángulo",  simbolo: "▲" },
    { nombre: "Rectángulo", simbolo: "▬" },
    { nombre: "Cruz",       simbolo: "✚" },
  ],

  // Representación ASCII de un círculo 16x16 (como lo "ve" el programa).
  asciiCirculo: [
    "................",
    ".......####.....",
    "......#....##...",
    "......#......#..",
    ".....#.......#..",
    ".............#..",
    ".....#.......#..",
    "......#......#..",
    "......#....##...",
    ".......####.....",
    "................",
  ],

  // Pasos de la arquitectura (para el diagrama de flujo).
  arquitectura: [
    "Imagen 16×16",
    "Conv 16 filtros (3×3, ReLU)",
    "MaxPooling 2×2",
    "Conv 32 filtros (3×3, ReLU)",
    "MaxPooling 2×2",
    "Densa 64 (ReLU)",
    "Dropout 0.3",
    "Softmax (5 clases)",
  ],

  // Fragmento del modelo en Keras.
  codigoKeras:
`modelo = keras.Sequential([
    keras.Input(shape=(16, 16, 1)),
    layers.Conv2D(16, (3,3), padding='same', activation='relu'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(32, (3,3), padding='same', activation='relu'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2,2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dropout(0.3),              # regularización
    layers.Dense(5, activation='softmax'),
])`,

  // Técnicas de regularización.
  regularizacion: [
    { nombre: "Dropout", desc: "Apaga neuronas al azar durante el entrenamiento para que la red no dependa de unas pocas." },
    { nombre: "Batch Normalization", desc: "Normaliza las activaciones tras cada convolución; estabiliza y acelera el aprendizaje." },
    { nombre: "Aumento de datos", desc: "Rotaciones, desplazamientos y zoom aleatorios para dar más variedad al conjunto." },
    { nombre: "Regularización L2 / EarlyStopping", desc: "Penaliza pesos grandes y detiene el entrenamiento cuando la validación deja de mejorar." },
  ],

  // Métricas globales reales.
  stats: [
    { valor: "91.3 %", etiqueta: "Exactitud en prueba" },
    { valor: "91.9 %", etiqueta: "Mejor época" },
    { valor: "5",      etiqueta: "Figuras reconocidas" },
  ],

  // Historial de aprendizaje (época, pérdida, acc_train, acc_test).
  // Usado para dibujar la curva en <canvas> con JavaScript.
  historial: [
    [1, 1.4871, 0.6250, 0.5250],
    [2, 1.0897, 0.7906, 0.6813],
    [3, 0.8552, 0.8469, 0.7688],
    [4, 0.7207, 0.8609, 0.7937],
    [5, 0.6461, 0.8875, 0.8000],
    [6, 0.5662, 0.9016, 0.8187],
    [7, 0.4980, 0.9109, 0.8313],
    [8, 0.4455, 0.9234, 0.8500],
    [9, 0.3983, 0.9281, 0.8812],
    [10, 0.3831, 0.9313, 0.8625],
    [11, 0.3509, 0.9297, 0.8938],
    [12, 0.3404, 0.9313, 0.8938],
    [13, 0.2818, 0.9469, 0.9062],
    [14, 0.2754, 0.9531, 0.9187],
    [15, 0.2782, 0.9641, 0.9125],
  ],

  // Matriz de confusión real (filas=real, columnas=predicho).
  etiquetasMatriz: ["Círc.", "Cuad.", "Triáng.", "Rect.", "Cruz"],
  matrizConfusion: [
    [29, 0, 2, 0, 1],
    [0, 27, 0, 4, 0],
    [2, 0, 26, 0, 0],
    [0, 5, 0, 35, 0],
    [0, 0, 0, 0, 29],
  ],

  conclusiones: [
    "Se logró un prototipo funcional que reconoce cinco figuras planas con cerca del 92 % de exactitud sobre datos nuevos.",
    "El enfoque convolucional fue el acertado: aprender filtros espaciales aprovecha la estructura de la imagen.",
    "Las técnicas de regularización mantuvieron controlado el sobreajuste y mejoraron la generalización.",
    "La solución es extensible: más figuras, mayor resolución o dibujos reales a mano alzada.",
  ],
};
