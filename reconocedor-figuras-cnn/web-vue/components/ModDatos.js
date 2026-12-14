/*
 * Módulo 2: Los datos de entrada.
 * Muestra el formato 16x16 y la vista ASCII de un círculo.
 */
const ModDatos = {
  name: "ModDatos",
  props: { data: { type: Object, required: true } },
  template: `
    <section class="modulo">
      <h2><span class="num">2</span> Los datos de entrada</h2>
      <p>Cada figura es una imagen de <strong>16 × 16 píxeles</strong> en escala de grises:
      el fondo vale 0 y el trazo vale 1. Para que el modelo generalice, cada imagen se dibuja
      con variaciones aleatorias de tamaño y posición. Así se genera un conjunto balanceado
      de cientos de imágenes por clase.</p>
      <p>Así «ve» el programa un círculo (cada <code>#</code> es un píxel encendido):</p>
      <div style="text-align:center">
        <div class="ascii"><span v-for="(fila, i) in data.asciiCirculo" :key="i">{{ fila }}<br></span></div>
      </div>
    </section>
  `,
};
