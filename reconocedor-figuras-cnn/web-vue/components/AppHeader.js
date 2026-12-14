/*
 * Componente: AppHeader
 * Encabezado de la aplicación. Recibe la metadata del proyecto por props.
 */
const AppHeader = {
  name: "AppHeader",
  props: {
    meta: { type: Object, required: true },
  },
  template: `
    <header class="app-header">
      <div class="wrap">
        <span class="tag">{{ meta.curso }} · Semana 8</span>
        <h1>Reconocimiento de figuras geométricas planas con una red convolucional (CNN)</h1>
        <p>Explicación interactiva del ejercicio, organizada en módulos. Cada sección es un componente Vue independiente.</p>
        <span class="vue-badge">⚡ Construido con Vue 3 (componentes modulares)</span>
      </div>
    </header>
  `,
};
