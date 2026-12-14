/*
 * Módulo 4: La arquitectura.
 * Dibuja el flujo de capas y muestra el código Keras.
 */
const ModArquitectura = {
  name: "ModArquitectura",
  props: { data: { type: Object, required: true } },
  template: `
    <section class="modulo">
      <h2><span class="num">4</span> La arquitectura</h2>
      <p>La red encadena dos bloques de <strong>convolución + pooling</strong> que extraen
      rasgos cada vez más abstractos, y termina en un clasificador que entrega la
      probabilidad de cada figura:</p>

      <div class="flow">
        <template v-for="(paso, i) in data.arquitectura" :key="i">
          <span class="box">{{ paso }}</span>
          <span class="arrow" v-if="i < data.arquitectura.length - 1">→</span>
        </template>
      </div>

      <ul class="clean">
        <li><strong>ReLU</strong> en las capas internas: introduce no linealidad para aprender patrones complejos.</li>
        <li><strong>Softmax</strong> en la salida: convierte las puntuaciones en una probabilidad por figura; gana la más alta.</li>
        <li><strong>Inicialización de He</strong> en los pesos, coherente con ReLU.</li>
      </ul>

      <h3>Definida en Keras (TensorFlow)</h3>
      <pre><code>{{ data.codigoKeras }}</code></pre>
    </section>
  `,
};
