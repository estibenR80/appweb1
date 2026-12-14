/*
 * Módulo 7: Conclusiones.
 */
const ModConclusiones = {
  name: "ModConclusiones",
  props: { data: { type: Object, required: true } },
  template: `
    <section class="modulo">
      <h2><span class="num">7</span> Conclusiones</h2>
      <ul class="clean">
        <li v-for="(c, i) in data.conclusiones" :key="i">{{ c }}</li>
      </ul>
    </section>
  `,
};
