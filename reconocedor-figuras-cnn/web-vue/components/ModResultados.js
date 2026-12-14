/*
 * Módulo 6: Resultados reales.
 * Dibuja la curva de aprendizaje en un <canvas> con JavaScript puro
 * (demuestra el uso del ciclo de vida de Vue con 'mounted') y muestra
 * la matriz de confusión real.
 */
const ModResultados = {
  name: "ModResultados",
  props: { data: { type: Object, required: true } },
  // Al montarse el componente, dibujamos la gráfica en el canvas.
  mounted() {
    this.dibujarCurva();
  },
  methods: {
    dibujarCurva() {
      const canvas = this.$refs.curva;
      if (!canvas) return;
      const ctx = canvas.getContext("2d");
      const W = canvas.width, H = canvas.height;
      const x0 = 50, y0 = 20, w = W - 80, h = H - 60;
      const hist = this.data.historial;
      const n = hist.length;

      ctx.clearRect(0, 0, W, H);

      // Rejilla horizontal y etiquetas del eje Y (0 a 1).
      ctx.strokeStyle = "#eee";
      ctx.fillStyle = "#5b6472";
      ctx.font = "11px Arial";
      for (let k = 0; k <= 10; k += 2) {
        const val = k / 10;
        const y = y0 + h - h * val;
        ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x0 + w, y); ctx.stroke();
        ctx.fillText(val.toFixed(1), 20, y + 4);
      }
      // Ejes
      ctx.strokeStyle = "#333";
      ctx.beginPath();
      ctx.moveTo(x0, y0); ctx.lineTo(x0, y0 + h); ctx.lineTo(x0 + w, y0 + h);
      ctx.stroke();

      // Etiquetas del eje X (épocas)
      for (let i = 0; i < n; i += 4) {
        const x = x0 + (w * i) / (n - 1);
        ctx.fillText(hist[i][0], x - 4, y0 + h + 18);
      }
      ctx.fillText("Época", x0 + w / 2 - 15, y0 + h + 34);

      // Función auxiliar para trazar una serie (índice 2=train, 3=test).
      const serie = (idx, color, dash) => {
        ctx.strokeStyle = color;
        ctx.lineWidth = 2;
        ctx.setLineDash(dash || []);
        ctx.beginPath();
        hist.forEach((row, i) => {
          const x = x0 + (w * i) / (n - 1);
          const y = y0 + h - h * row[idx];
          i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
        });
        ctx.stroke();
        ctx.setLineDash([]);
      };

      serie(2, "#1f77b4");          // exactitud entrenamiento
      serie(3, "#2ca02c");          // exactitud prueba

      // Pérdida normalizada a su máximo (línea discontinua roja).
      const pmax = Math.max(...hist.map((r) => r[1]));
      ctx.strokeStyle = "#d62728";
      ctx.lineWidth = 2;
      ctx.setLineDash([5, 3]);
      ctx.beginPath();
      hist.forEach((row, i) => {
        const x = x0 + (w * i) / (n - 1);
        const y = y0 + h - h * (row[1] / pmax);
        i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      });
      ctx.stroke();
      ctx.setLineDash([]);

      // Leyenda
      const leg = [
        ["#1f77b4", "Exactitud entrenamiento"],
        ["#2ca02c", "Exactitud prueba"],
        ["#d62728", "Pérdida (normalizada)"],
      ];
      leg.forEach(([c, t], i) => {
        const ly = y0 + 6 + i * 16;
        ctx.fillStyle = c;
        ctx.fillRect(x0 + w - 165, ly, 14, 8);
        ctx.fillStyle = "#333";
        ctx.fillText(t, x0 + w - 147, ly + 8);
      });
    },
    // Marca con color la diagonal (aciertos) de la matriz de confusión.
    esDiagonal(i, j) {
      return i === j;
    },
  },
  template: `
    <section class="modulo">
      <h2><span class="num">6</span> Resultados reales</h2>
      <p>El prototipo se entrenó y evaluó de verdad. Estas son las cifras medidas sobre el
      conjunto de prueba (imágenes nunca vistas durante el entrenamiento):</p>

      <div class="stats">
        <div class="stat" v-for="s in data.stats" :key="s.etiqueta">
          <div class="big">{{ s.valor }}</div>
          <div class="lbl">{{ s.etiqueta }}</div>
        </div>
      </div>

      <h3>Curva de aprendizaje</h3>
      <p class="lead">Dibujada en tiempo real con JavaScript sobre un elemento
      &lt;canvas&gt;, usando el hook <code>mounted</code> de Vue.</p>
      <canvas ref="curva" width="640" height="360"></canvas>

      <h3>Matriz de confusión (conjunto de prueba)</h3>
      <p class="lead">Cada fila es la figura real; cada columna, lo que predijo la red.
      La diagonal (resaltada) son los aciertos.</p>
      <table>
        <tr>
          <th>Real \\ Predicho</th>
          <th v-for="et in data.etiquetasMatriz" :key="et">{{ et }}</th>
        </tr>
        <tr v-for="(fila, i) in data.matrizConfusion" :key="i">
          <td class="rowlabel">{{ data.figuras[i].nombre }}</td>
          <td v-for="(val, j) in fila" :key="j" :class="{ diag: esDiagonal(i, j) }">{{ val }}</td>
        </tr>
      </table>
      <p>La <strong>cruz</strong> se reconoce perfectamente por su forma inconfundible.
      Los pocos errores se concentran entre <strong>cuadrado y rectángulo</strong>: comparten
      lados y esquinas rectas, y a 16×16 píxeles se parecen mucho.</p>
    </section>
  `,
};
