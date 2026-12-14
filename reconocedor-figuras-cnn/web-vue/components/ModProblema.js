/*
 * Módulo 1: El problema.
 * Presenta la problemática y las figuras a reconocer.
 */
const ModProblema = {
  name: "ModProblema",
  props: { data: { type: Object, required: true } },
  template: `
    <section class="modulo">
      <h2><span class="num">1</span> El problema</h2>
      <p>Para una persona es trivial decir si un dibujo es un círculo o un triángulo.
      Para una computadora no: solo ve una cuadrícula de números (los píxeles) y debe
      <strong>descubrir por sí misma</strong> qué patrones definen cada forma. Este
      reconocimiento está detrás de la digitalización de planos, la lectura de diagramas
      o la interpretación de bocetos a mano alzada.</p>
      <p>El objetivo es un <strong>prototipo semifuncional</strong> que reciba la imagen de
      una figura y prediga de cuál de estas cinco se trata:</p>
      <div class="cards">
        <div class="card" v-for="f in data.figuras" :key="f.nombre">
          <div class="fig">{{ f.simbolo }}</div>
          <div class="nombre">{{ f.nombre }}</div>
        </div>
      </div>
    </section>
  `,
};
