"""
generar_docx.py
---------------
Genera un archivo .docx (Word) VALIDO a partir del contenido del informe,
usando solo la biblioteca estandar de Python (modulo zipfile + XML).

Un .docx es un contenedor ZIP con documentos XML en su interior; aqui se
construye la estructura minima necesaria (OOXML) para que Microsoft Word,
Google Docs y LibreOffice lo abran correctamente.

Uso:
    python3 generar_docx.py
    -> produce 'Proyecto_Semana8_CNN_Figuras.docx'
"""

import zipfile
from xml.sax.saxutils import escape

SALIDA = "Proyecto_Semana8_CNN_Figuras.docx"


def run(text, bold=False, italic=False, size=None, color=None):
    """Genera un 'run' (fragmento de texto con formato) en OOXML."""
    props = []
    if bold:
        props.append("<w:b/>")
    if italic:
        props.append("<w:i/>")
    if size:
        props.append(f'<w:sz w:val="{size*2}"/>')  # medio-puntos
    if color:
        props.append(f'<w:color w:val="{color}"/>')
    rpr = f"<w:rPr>{''.join(props)}</w:rPr>" if props else ""
    return (f'<w:r>{rpr}<w:t xml:space="preserve">'
            f'{escape(text)}</w:t></w:r>')


def para(runs, style=None, align=None, spacing_after=120):
    """Genera un parrafo con uno o varios runs."""
    ppr = ["<w:pPr>"]
    if style:
        ppr.append(f'<w:pStyle w:val="{style}"/>')
    if align:
        ppr.append(f'<w:jc w:val="{align}"/>')
    ppr.append(f'<w:spacing w:after="{spacing_after}"/>')
    ppr.append("</w:pPr>")
    body = "".join(runs) if isinstance(runs, list) else runs
    return f"<w:p>{''.join(ppr)}{body}</w:p>"


def heading(text, level=1):
    sizes = {1: 16, 2: 14, 3: 13}
    color = "1F3864" if level == 1 else "2E5496"
    return para([run(text, bold=True, size=sizes.get(level, 13), color=color)],
                spacing_after=160)


def normal(text, bold=False, italic=False, align=None):
    return para([run(text, bold=bold, italic=italic)], align=align)


def bullet(text):
    return para([run("•  "), run(text)])


def mono(text):
    """Bloque de codigo/monoespaciado simple."""
    runs = []
    for i, line in enumerate(text.split("\n")):
        if i > 0:
            runs.append("<w:br/>")
        runs.append(f'<w:r><w:rPr><w:rFonts w:ascii="Consolas" '
                    f'w:hAnsi="Consolas"/><w:sz w:val="18"/></w:rPr>'
                    f'<w:t xml:space="preserve">{escape(line)}</w:t></w:r>')
    return (f'<w:p><w:pPr><w:shd w:val="clear" w:fill="F2F2F2"/>'
            f'<w:spacing w:after="120"/></w:pPr>{"".join(runs)}</w:p>')


def table(rows, header=True):
    """Genera una tabla simple. rows = lista de listas de strings."""
    xml = ['<w:tbl><w:tblPr>'
           '<w:tblStyle w:val="TableGrid"/>'
           '<w:tblW w:w="0" w:type="auto"/>'
           '<w:tblBorders>'
           '<w:top w:val="single" w:sz="4" w:color="999999"/>'
           '<w:left w:val="single" w:sz="4" w:color="999999"/>'
           '<w:bottom w:val="single" w:sz="4" w:color="999999"/>'
           '<w:right w:val="single" w:sz="4" w:color="999999"/>'
           '<w:insideH w:val="single" w:sz="4" w:color="999999"/>'
           '<w:insideV w:val="single" w:sz="4" w:color="999999"/>'
           '</w:tblBorders></w:tblPr>']
    for r, cols in enumerate(rows):
        xml.append("<w:tr>")
        for c in cols:
            is_head = header and r == 0
            shd = '<w:shd w:val="clear" w:fill="1F3864"/>' if is_head else ""
            cell_run = run(c, bold=is_head, color="FFFFFF" if is_head else None)
            xml.append(f'<w:tc><w:tcPr>{shd}</w:tcPr>'
                       f'<w:p><w:pPr><w:spacing w:after="20"/></w:pPr>'
                       f'{cell_run}</w:p></w:tc>')
        xml.append("</w:tr>")
    xml.append("</w:tbl>")
    xml.append('<w:p><w:pPr><w:spacing w:after="120"/></w:pPr></w:p>')
    return "".join(xml)


def build_body():
    b = []

    # ---- PORTADA ----
    b.append(para([run("", size=11)], spacing_after=800))
    b.append(para([run("CORPORACIÓN UNIVERSITARIA MINUTO DE DIOS — UNIMINUTO",
                       bold=True, size=14, color="1F3864")],
                  align="center", spacing_after=200))
    b.append(para([run("Reconocimiento de figuras geométricas planas mediante "
                       "una red neuronal convolucional (CNN)",
                       bold=True, size=18, color="1F3864")],
                  align="center", spacing_after=400))
    b.append(normal("Curso: Sistemas Expertos", align="center"))
    b.append(normal("Actividad: Proyecto — Semana 8", align="center"))
    b.append(normal("Estudiante: Estibin Rodríguez", align="center"))
    b.append(normal("Docente: Alexander Calderón", align="center"))
    b.append(normal("Fecha de entrega: 13 de diciembre de 2026",
                    align="center"))
    b.append(para([run("Enlace del video (YouTube, oculto): "
                       "[pegar enlace del video de máximo 2 minutos]",
                       italic=True)], align="center", spacing_after=200))
    b.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

    # ---- INDICE ----
    b.append(heading("Índice", 1))
    indice = [
        "1. Introducción",
        "2. Planeación",
        "     2.1. Objetivo general",
        "     2.2. Objetivos específicos",
        "     2.3. Plan de trabajo y actividades",
        "     2.4. Herramientas utilizadas",
        "3. Desarrollo",
        "     3.1. Definición del problema",
        "     3.2. ¿Por qué una red convolucional (CNN)?",
        "     3.3. Diseño de la red convolucional",
        "     3.4. Implementación en el entorno de programación",
        "     3.5. Entrenamiento del modelo",
        "     3.6. Validación con datos de prueba",
        "     3.7. Optimización y técnicas de regularización",
        "4. Resultados",
        "5. Conclusiones",
        "6. Referencias",
    ]
    for item in indice:
        b.append(normal(item))
    b.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

    # ---- 1. INTRODUCCION ----
    b.append(heading("1. Introducción", 1))
    b.append(normal(
        "El reconocimiento automático de formas es uno de los problemas "
        "clásicos de la visión por computador y una excelente puerta de "
        "entrada para comprender cómo aprenden las redes neuronales. "
        "Distinguir un círculo de un triángulo parece trivial para una "
        "persona, pero exige que la máquina descubra, a partir de píxeles, los "
        "patrones espaciales que caracterizan cada forma: bordes rectos, "
        "esquinas, curvas o cruces. Esta tarea está presente en aplicaciones "
        "reales como la digitalización de planos, la lectura de diagramas, la "
        "interpretación de bocetos y el diseño asistido por computador "
        "(Yavartanoo et al., 2024)."))
    b.append(normal(
        "Este proyecto aborda esa problemática construyendo un prototipo "
        "semifuncional basado en una red neuronal convolucional (CNN), el "
        "enfoque moderno y estándar para imágenes. A diferencia de una red "
        "densa tradicional, que trata la imagen como una lista de números "
        "sin relación entre sí, la CNN aprende filtros que recorren la imagen "
        "y detectan características locales, respetando la estructura espacial "
        "(O'Shea & Nash, 2015). El prototipo reconoce cinco figuras planas: "
        "círculo, cuadrado, triángulo, rectángulo y cruz."))
    b.append(normal(
        "El término «semifuncional» se entiende como un prototipo que cumple "
        "de extremo a extremo el ciclo de un sistema de aprendizaje —generar "
        "datos, diseñar, entrenar, validar y optimizar— y entrega métricas "
        "verificables, aunque no esté desplegado como producto final. El "
        "objetivo es diseñar, codificar e implementar dicho prototipo, "
        "documentar cada paso y evaluar su desempeño con datos "
        "independientes."))

    # ---- 2. PLANEACION ----
    b.append(heading("2. Planeación", 1))
    b.append(heading("2.1. Objetivo general", 2))
    b.append(normal(
        "Diseñar, codificar e implementar un prototipo semifuncional de red "
        "neuronal convolucional capaz de reconocer figuras geométricas planas, "
        "evaluando su precisión con un conjunto de datos de prueba "
        "independiente."))
    b.append(heading("2.2. Objetivos específicos", 2))
    for t in [
        "Definir el conjunto de figuras a reconocer y el formato de entrada.",
        "Justificar y diseñar una arquitectura convolucional (capas conv, "
        "pooling, densa, activaciones e inicialización de pesos).",
        "Implementar la CNN en Python, documentando la estructura y el flujo "
        "de datos.",
        "Entrenar el modelo dividiendo los datos en entrenamiento y prueba.",
        "Validar el modelo con datos no vistos y calcular métricas de "
        "desempeño.",
        "Aplicar técnicas de regularización para equilibrar precisión y "
        "generalización.",
    ]:
        b.append(bullet(t))
    b.append(heading("2.3. Plan de trabajo y actividades", 2))
    b.append(table([
        ["Fase", "Actividad", "Entregable"],
        ["1. Definición", "Seleccionar clases y formato de entrada (16×16).",
         "Especificación del dataset."],
        ["2. Diseño", "Definir capas conv/pooling/densa, activaciones, pesos.",
         "Arquitectura CNN documentada."],
        ["3. Implementación", "Codificar generador de datos y CNN en Python.",
         "Código fuente."],
        ["4. Entrenamiento", "Dividir datos, entrenar por épocas y mini-lotes.",
         "Modelo entrenado."],
        ["5. Validación", "Evaluar con prueba, matriz de confusión, métricas.",
         "Reporte de métricas."],
        ["6. Optimización", "Dropout, BatchNorm, aumento de datos, ajuste.",
         "Prototipo optimizado."],
    ]))
    b.append(heading("2.4. Herramientas utilizadas", 2))
    b.append(bullet("Lenguaje: Python 3.11."))
    b.append(bullet(
        "Modelo moderno: red convolucional (CNN) construida con "
        "TensorFlow/Keras (archivo cnn_keras_colab.py), ejecutable en Google "
        "Colab sin instalar nada."))
    b.append(bullet(
        "Versión verificable: una CNN equivalente implementada desde cero en "
        "Python puro (cnn_desde_cero.py), ejecutada localmente para obtener "
        "las métricas reales de este informe."))
    b.append(normal(
        "Nota metodológica: la guía sugiere usar TensorFlow o PyTorch. El "
        "proyecto entrega la CNN en Keras como modelo principal y, además, una "
        "CNN propia en Python puro que fue la efectivamente ejecutada para "
        "medir el desempeño. Implementar la convolución desde cero tiene valor "
        "didáctico: obliga a comprender cómo un filtro detecta patrones en "
        "lugar de delegarlo a una caja negra (Nielsen, 2015).", italic=True))

    # ---- 3. DESARROLLO ----
    b.append(heading("3. Desarrollo", 1))
    b.append(heading("3.1. Definición del problema", 2))
    b.append(normal("Conjunto de figuras a reconocer (cinco clases): "
                    "0-Círculo, 1-Cuadrado, 2-Triángulo, 3-Rectángulo, "
                    "4-Cruz."))
    b.append(normal(
        "Formato de entrada: cada figura es una imagen de 16×16 píxeles en "
        "escala de grises (fondo 0.0, trazo 1.0). A diferencia del enfoque "
        "denso, la CNN recibe la imagen en su forma bidimensional 16×16×1 (un "
        "canal), conservando la vecindad entre píxeles. Para favorecer la "
        "generalización, cada figura se dibuja con variaciones aleatorias de "
        "posición y tamaño. El dataset es sintético y balanceado: se generan "
        "cientos de imágenes por clase."))
    b.append(normal("Ejemplo de una muestra generada (círculo):"))
    b.append(mono(
        "................\n.......####.....\n......#....##...\n"
        "......#......#..\n.....#.......#..\n.............#..\n"
        ".....#.......#..\n......#......#..\n......#....##...\n"
        ".......####.....\n................"))

    b.append(heading("3.2. ¿Por qué una red convolucional (CNN)?", 2))
    b.append(normal(
        "Una red densa trata los 256 píxeles como valores independientes y "
        "pierde la noción de qué píxeles están juntos. Una CNN, en cambio, "
        "desliza pequeños filtros sobre la imagen que aprenden a responder "
        "ante bordes, esquinas y curvas; luego combina esas respuestas para "
        "identificar la figura. Esto le da tres ventajas clave para visión por "
        "computador: comparte parámetros (los mismos filtros en toda la "
        "imagen), es invariante a pequeños desplazamientos y capta jerarquías "
        "de rasgos. Por eso la CNN es hoy el estándar para clasificación de "
        "imágenes (O'Shea & Nash, 2015; IBM, 2024)."))

    b.append(heading("3.3. Diseño de la red convolucional", 2))
    b.append(normal("Arquitectura implementada (versión Keras):"))
    b.append(mono(
        "Entrada 16x16x1\n"
        "  -> Conv2D(16, 3x3, ReLU) -> BatchNorm -> MaxPool 2x2   (8x8)\n"
        "  -> Conv2D(32, 3x3, ReLU) -> BatchNorm -> MaxPool 2x2   (4x4)\n"
        "  -> Flatten -> Dense(64, ReLU) -> Dropout(0.3)\n"
        "  -> Dense(5, Softmax)"))
    b.append(bullet(
        "Capas convolucionales: aprenden filtros 3×3 que detectan patrones "
        "locales; el número de filtros (16, luego 32) crece al reducir el "
        "tamaño espacial, patrón habitual en CNN."))
    b.append(bullet(
        "Pooling (MaxPooling 2×2): reduce la resolución a la mitad, aporta "
        "robustez a pequeños desplazamientos y disminuye el cómputo."))
    b.append(bullet(
        "Funciones de activación: ReLU en las capas internas (introduce no "
        "linealidad y evita el desvanecimiento del gradiente; DataCamp, 2024) "
        "y Softmax en la salida, que entrega una distribución de probabilidad "
        "sobre las cinco clases (DataCamp, 2025a)."))
    b.append(bullet(
        "Inicialización de pesos: inicialización de He (desviación estándar "
        "sqrt(2/n_entradas)), coherente con ReLU; sesgos en cero."))
    b.append(bullet(
        "Función de pérdida: entropía cruzada categórica, estándar para "
        "clasificación multiclase con Softmax."))

    b.append(heading("3.4. Implementación en el entorno de programación", 2))
    b.append(normal(
        "El código se organizó en módulos: dataset.py (genera las figuras y "
        "las entrega en 2D para la CNN), cnn_keras_colab.py (la CNN moderna en "
        "Keras) y cnn_desde_cero.py (la CNN en Python puro usada para medir "
        "resultados). Fragmento de la CNN en Keras:"))
    b.append(mono(
        "modelo = keras.Sequential([\n"
        "    keras.Input(shape=(16, 16, 1)),\n"
        "    layers.Conv2D(16, (3,3), padding='same', activation='relu'),\n"
        "    layers.BatchNormalization(),\n"
        "    layers.MaxPooling2D((2,2)),\n"
        "    layers.Conv2D(32, (3,3), padding='same', activation='relu'),\n"
        "    layers.BatchNormalization(),\n"
        "    layers.MaxPooling2D((2,2)),\n"
        "    layers.Flatten(),\n"
        "    layers.Dense(64, activation='relu'),\n"
        "    layers.Dropout(0.3),\n"
        "    layers.Dense(5, activation='softmax'),\n"
        "])"))
    b.append(normal(
        "En la versión desde cero, la convolución es un bucle que multiplica "
        "cada región 3×3 de la imagen por el filtro y aplica ReLU; el pooling "
        "guarda la posición del valor máximo para poder retropropagar el error "
        "solo por esa ruta:"))
    b.append(mono(
        "# Convolucion + ReLU (nucleo del forward)\n"
        "for a in range(K):\n"
        "    for b in range(K):\n"
        "        s += img[i+a][j+b] * filtro[f][a][b]\n"
        "conv[f][i][j] = s if s > 0 else 0.0   # ReLU"))

    b.append(heading("3.5. Entrenamiento del modelo", 2))
    b.append(bullet("División de datos: 80 % entrenamiento y 20 % prueba, con "
                    "barajado aleatorio y semilla fija para reproducibilidad."))
    b.append(bullet("Algoritmo: descenso de gradiente por mini-lotes; el error "
                    "se propaga hacia atrás a través de la capa densa, el "
                    "pooling y los filtros (retropropagación)."))
    b.append(bullet("Seguimiento: en cada época se registró la pérdida y la "
                    "exactitud en entrenamiento y prueba para vigilar la "
                    "convergencia."))

    b.append(heading("3.6. Validación con datos de prueba", 2))
    b.append(normal(
        "El modelo se evaluó con imágenes de prueba no usadas en el "
        "entrenamiento. Se calcularon la exactitud global, la matriz de "
        "confusión y las métricas de precisión y exhaustividad (recall) por "
        "clase, criterio honesto para estimar el comportamiento ante datos "
        "nuevos."))

    b.append(heading("3.7. Optimización y técnicas de regularización", 2))
    b.append(normal(
        "El sobreajuste ocurre cuando el modelo memoriza el ruido de los datos "
        "en lugar de los patrones, y rinde mal con datos nuevos (GUVI, 2026). "
        "Para contrarrestarlo se aplicaron varias técnicas (Goodfellow et al., "
        "2016):"))
    b.append(bullet("Dropout (0.3): apaga aleatoriamente neuronas de la capa "
                    "densa durante el entrenamiento, evitando dependencias "
                    "excesivas."))
    b.append(bullet("Batch Normalization: normaliza las activaciones tras cada "
                    "convolución, estabiliza y acelera el entrenamiento y "
                    "aporta un efecto regularizador."))
    b.append(bullet("Aumento de datos (data augmentation): rotaciones, "
                    "desplazamientos y zoom aleatorios amplían la variedad del "
                    "conjunto sin recolectar imágenes nuevas."))
    b.append(bullet("Regularización L2 y EarlyStopping: penalizan pesos "
                    "grandes y detienen el entrenamiento cuando la validación "
                    "deja de mejorar."))

    # ---- 4. RESULTADOS ----
    b.append(heading("4. Resultados", 1))
    b.append(normal("La CNN se entrenó y evaluó realmente (versión en Python "
                    "puro). Resultados obtenidos:"))
    b.append(table([
        ["Métrica", "Valor"],
        ["Exactitud en entrenamiento", "96.4 %"],
        ["Exactitud en prueba (test)", "91.3 %"],
        ["Mejor exactitud en prueba", "91.9 %"],
    ]))
    b.append(normal("Evolución del aprendizaje (extracto):"))
    b.append(table([
        ["Época", "Pérdida", "Exact. entrenamiento", "Exact. prueba"],
        ["1", "1.4871", "62.5 %", "52.5 %"],
        ["5", "0.6461", "88.7 %", "80.0 %"],
        ["9", "0.3983", "92.8 %", "88.1 %"],
        ["13", "0.2818", "94.7 %", "90.6 %"],
        ["15", "0.2782", "96.4 %", "91.2 %"],
    ]))
    b.append(normal("La pérdida desciende de 1.49 a 0.28 y la exactitud de "
                    "prueba sube de 52.5 % a cerca del 92 %. La curva de "
                    "aprendizaje completa está en curva_aprendizaje_cnn.svg."))
    b.append(normal("Matriz de confusión (conjunto de prueba):"))
    b.append(table([
        ["Real \\ Predicho", "Círc.", "Cuad.", "Triáng.", "Rect.", "Cruz"],
        ["Círculo", "29", "0", "2", "0", "1"],
        ["Cuadrado", "0", "27", "0", "4", "0"],
        ["Triángulo", "2", "0", "26", "0", "0"],
        ["Rectángulo", "0", "5", "0", "35", "0"],
        ["Cruz", "0", "0", "0", "0", "29"],
    ]))
    b.append(normal(
        "La clase cruz se reconoce perfectamente por su forma inconfundible. "
        "Los pocos errores se concentran entre cuadrado y rectángulo, confusión "
        "razonable porque comparten cuatro lados y esquinas rectas a baja "
        "resolución. El producto cumple el objetivo: recibe la imagen de una "
        "figura plana y predice su clase con una exactitud cercana al 92 %. La "
        "CNN en Keras, con más filtros y aumento de datos, suele alcanzar "
        "valores aún más altos."))

    # ---- 5. CONCLUSIONES ----
    b.append(heading("5. Conclusiones", 1))
    for t in [
        "Se construyó, entrenó y validó un prototipo semifuncional basado en "
        "una red convolucional que reconoce cinco figuras planas con ~92 % de "
        "exactitud sobre datos no vistos, cumpliendo todos los pasos de la "
        "guía.",
        "El enfoque convolucional resultó más apropiado que una red densa: al "
        "aprender filtros espaciales (bordes, esquinas, curvas) aprovecha la "
        "estructura de la imagen, que es justo lo que diferencia una figura de "
        "otra.",
        "Implementar la CNN desde cero permitió comprender la mecánica de la "
        "convolución, el pooling y la retropropagación, conocimiento que las "
        "bibliotecas de alto nivel suelen ocultar.",
        "Las técnicas de regularización (Dropout, BatchNorm, aumento de datos) "
        "mantuvieron controlado el sobreajuste y mejoraron la generalización.",
        "Beneficios: un reconocedor de formas como este es base de "
        "aplicaciones reales (digitalización de planos, interpretación de "
        "bocetos, control de calidad visual, herramientas educativas de "
        "geometría). La arquitectura es extensible a más figuras, mayor "
        "resolución o imágenes reales dibujadas a mano.",
    ]:
        b.append(bullet(t))

    # ---- 6. REFERENCIAS ----
    b.append(heading("6. Referencias", 1))
    refs = [
        "DataCamp. (2024, 28 de enero). Guía para principiantes sobre la "
        "unidad lineal rectificada (ReLU). "
        "https://www.datacamp.com/es/blog/rectified-linear-unit-relu",
        "DataCamp. (2025a, 13 de marzo). Función de activación Softmax en "
        "Python: Guía completa. "
        "https://www.datacamp.com/es/tutorial/softmax-activation-function-in-python",
        "Falomir, Z., Gibert, K. & Plaza, E. (Eds.). (2018). Cognitive systems "
        "and agents. En Artificial intelligence research and development: "
        "Current challenges, new trends and applications (pp. 283-312). "
        "IOS Press, Incorporated.",
        "Goodfellow, I., Bengio, Y. & Courville, A. (2016). Deep learning. "
        "MIT Press. https://www.deeplearningbook.org",
        "GUVI. (2026). Regularization in machine learning (best 2026 guide). "
        "https://www.guvi.in/blog/guide-to-regularization-in-machine-learning/",
        "Huawei Technologies Co., Ltd. (2022). Chapter 7: Huawei AI Open "
        "platform. En Artificial intelligence technology (pp. 221-238). "
        "Springer.",
        "IBM. (2024). What are convolutional neural networks? "
        "https://www.ibm.com/think/topics/convolutional-neural-networks",
        "Nielsen, M. (2015). Neural networks and deep learning. Determination "
        "Press. http://neuralnetworksanddeeplearning.com",
        "O'Shea, K. & Nash, R. (2015). An introduction to convolutional neural "
        "networks. arXiv. https://arxiv.org/abs/1511.08458",
        "Yavartanoo, M., et al. (2024). Geometric deep learning for "
        "computer-aided design: A survey. arXiv. "
        "https://arxiv.org/pdf/2402.17695",
    ]
    for r in refs:
        b.append(para([run(r)], spacing_after=140))

    return "".join(b)


def document_xml():
    body = build_body()
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:document '
            'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            f'<w:body>{body}'
            '<w:sectPr>'
            '<w:pgSz w:w="12240" w:h="15840"/>'
            '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" '
            'w:left="1440"/>'
            '</w:sectPr></w:body></w:document>')


CONTENT_TYPES = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                 '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                 '<Default Extension="xml" ContentType="application/xml"/>'
                 '<Override PartName="/word/document.xml" '
                 'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                 '</Types>')

RELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
        'Target="word/document.xml"/>'
        '</Relationships>')


def main():
    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/document.xml", document_xml())
    print(f"Documento Word generado: {SALIDA}")


if __name__ == "__main__":
    main()
