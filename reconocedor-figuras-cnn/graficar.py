"""
graficar.py
-----------
Genera una grafica SVG (sin librerias externas) de la curva de aprendizaje
a partir del historial guardado en 'resultados.txt'. El SVG se puede abrir
en cualquier navegador e insertar como imagen en el documento de Word.

Uso:
    python3 graficar.py
"""


def leer_historial(ruta="resultados_cnn.txt"):
    epocas, perdidas, acc_tr, acc_te = [], [], [], []
    leyendo = False
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            if linea.startswith("Historial"):
                leyendo = True
                continue
            if leyendo:
                partes = linea.strip().split("\t")
                if len(partes) == 4:
                    e, p, atr, ate = partes
                    epocas.append(int(e))
                    perdidas.append(float(p))
                    acc_tr.append(float(atr))
                    acc_te.append(float(ate))
                else:
                    break
    return epocas, perdidas, acc_tr, acc_te


def _puntos(epocas, valores, x0, y0, w, h, ymin, ymax):
    pts = []
    n = len(epocas)
    for i in range(n):
        x = x0 + (w * i / (n - 1))
        y = y0 + h - h * (valores[i] - ymin) / (ymax - ymin)
        pts.append(f"{x:.1f},{y:.1f}")
    return " ".join(pts)


def generar_svg(salida="curva_aprendizaje_cnn.svg"):
    epocas, perdidas, acc_tr, acc_te = leer_historial()
    W, H = 640, 400
    x0, y0, w, h = 60, 30, 540, 300

    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'font-family="Arial" font-size="12">']
    svg.append(f'<rect width="{W}" height="{H}" fill="white"/>')
    svg.append(f'<text x="{W/2}" y="18" text-anchor="middle" '
               f'font-size="15" font-weight="bold">'
               f'Curva de aprendizaje (CNN)</text>')

    # Ejes
    svg.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+h}" stroke="black"/>')
    svg.append(f'<line x1="{x0}" y1="{y0+h}" x2="{x0+w}" y2="{y0+h}" stroke="black"/>')

    # Rejilla + etiquetas eje Y (0 a 1 para exactitud)
    for k in range(0, 11, 2):
        val = k / 10
        y = y0 + h - h * val
        svg.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+w}" y2="{y:.1f}" '
                   f'stroke="#eee"/>')
        svg.append(f'<text x="{x0-8}" y="{y+4:.1f}" text-anchor="end">{val:.1f}</text>')

    # Etiquetas eje X
    for i in range(0, len(epocas), 5):
        x = x0 + (w * i / (len(epocas) - 1))
        svg.append(f'<text x="{x:.1f}" y="{y0+h+18}" text-anchor="middle">'
                   f'{epocas[i]}</text>')
    svg.append(f'<text x="{x0+w/2}" y="{H-5}" text-anchor="middle">Epoca</text>')

    # Curvas de exactitud (train y test), escala 0-1
    svg.append(f'<polyline fill="none" stroke="#1f77b4" stroke-width="2" '
               f'points="{_puntos(epocas, acc_tr, x0, y0, w, h, 0, 1)}"/>')
    svg.append(f'<polyline fill="none" stroke="#2ca02c" stroke-width="2" '
               f'points="{_puntos(epocas, acc_te, x0, y0, w, h, 0, 1)}"/>')

    # Curva de perdida (normalizada a su maximo para visualizar)
    pmax = max(perdidas)
    perd_norm = [p / pmax for p in perdidas]
    svg.append(f'<polyline fill="none" stroke="#d62728" stroke-width="2" '
               f'stroke-dasharray="5,3" '
               f'points="{_puntos(epocas, perd_norm, x0, y0, w, h, 0, 1)}"/>')

    # Leyenda
    leyenda = [("#1f77b4", "Exactitud entrenamiento"),
               ("#2ca02c", "Exactitud prueba"),
               ("#d62728", "Perdida (normalizada)")]
    ly = y0 + 10
    for color, texto in leyenda:
        svg.append(f'<rect x="{x0+w-180}" y="{ly-10}" width="18" height="10" '
                   f'fill="{color}"/>')
        svg.append(f'<text x="{x0+w-158}" y="{ly}">{texto}</text>')
        ly += 18

    svg.append('</svg>')

    with open(salida, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print(f"Grafica guardada en '{salida}'.")


if __name__ == "__main__":
    generar_svg()
