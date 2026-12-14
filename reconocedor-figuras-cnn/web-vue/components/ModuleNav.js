/*
 * Componente: ModuleNav
 * Barra de navegación entre módulos. Emite un evento 'seleccionar' con el
 * índice del módulo elegido; el componente raíz decide qué mostrar.
 */
const ModuleNav = {
  name: "ModuleNav",
  props: {
    modulos: { type: Array, required: true },
    activo: { type: Number, required: true },
  },
  emits: ["seleccionar"],
  template: `
    <nav class="module-nav">
      <div class="wrap">
        <button
          v-for="(m, i) in modulos"
          :key="m.id"
          :class="{ activo: i === activo }"
          @click="$emit('seleccionar', i)"
        >{{ i + 1 }}. {{ m.titulo }}</button>
      </div>
    </nav>
  `,
};
