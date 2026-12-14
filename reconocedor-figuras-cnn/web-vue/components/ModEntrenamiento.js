/*
 * Módulo 5: Entrenamiento y regularización.
 */
const ModEntrenamiento = {
  name: "ModEntrenamiento",
  props: { data: { type: Object, required: true } },
  template: `
    <section class="modulo">
      <h2><span class="num">5</span> Entrenamiento y regularización</h2>
      <p>Los datos se dividen en <strong>80 % entrenamiento</strong> y
      <strong>20 % prueba</strong>. La red aprende por <em>retropropagación</em>: compara su
      predicción con la respuesta correcta y ajusta sus filtros y pesos para equivocarse
      menos, época tras época.</p>
      <p>Para evitar que el modelo <strong>memorice</strong> en lugar de aprender
      (sobreajuste), se usan varias técnicas de regularización:</p>
      <div class="reg-grid">
        <div class="reg-card" v-for="r in data.regularizacion" :key="r.nombre">
          <strong>{{ r.nombre }}</strong>
          <p style="margin:6px 0 0">{{ r.desc }}</p>
        </div>
      </div>
    </section>
  `,
};
