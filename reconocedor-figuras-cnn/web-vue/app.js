/*
 * app.js
 * ------
 * Aplicación raíz Vue. Registra todos los componentes modulares, mantiene el
 * estado del módulo activo y orquesta la navegación entre secciones.
 *
 * Patrón: un solo estado (moduloActivo) en la raíz; los hijos emiten eventos
 * para cambiarlo. El componente del módulo actual se resuelve dinámicamente
 * con <component :is="...">.
 */
const { createApp } = Vue;

const App = {
  name: "App",
  // Componentes hijos registrados localmente.
  components: {
    AppHeader,
    ModuleNav,
    ModProblema,
    ModDatos,
    ModPorQueCNN,
    ModArquitectura,
    ModEntrenamiento,
    ModResultados,
    ModConclusiones,
  },
  data() {
    return {
      proyecto: window.PROYECTO,
      moduloActivo: 0,
    };
  },
  computed: {
    // Nombre del componente a renderizar según el módulo seleccionado.
    componenteActual() {
      return this.proyecto.modulos[this.moduloActivo].componente;
    },
    esPrimero() { return this.moduloActivo === 0; },
    esUltimo() { return this.moduloActivo === this.proyecto.modulos.length - 1; },
  },
  methods: {
    irA(indice) {
      this.moduloActivo = indice;
      window.scrollTo({ top: 0, behavior: "smooth" });
    },
    anterior() { if (!this.esPrimero) this.irA(this.moduloActivo - 1); },
    siguiente() { if (!this.esUltimo) this.irA(this.moduloActivo + 1); },
  },
  template: `
    <app-header :meta="proyecto.meta"></app-header>

    <module-nav
      :modulos="proyecto.modulos"
      :activo="moduloActivo"
      @seleccionar="irA"
    ></module-nav>

    <main>
      <!-- Render dinámico del módulo activo. :key fuerza recrear el
           componente al cambiar, reactivando el hook 'mounted' (canvas). -->
      <transition name="fade" mode="out-in">
        <component
          :is="componenteActual"
          :key="componenteActual"
          :data="proyecto"
        ></component>
      </transition>

      <div class="pager">
        <button :disabled="esPrimero" @click="anterior">← Anterior</button>
        <button :disabled="esUltimo" @click="siguiente">Siguiente →</button>
      </div>
    </main>

    <footer>
      {{ proyecto.meta.actividad }} · Curso {{ proyecto.meta.curso }} · {{ proyecto.meta.institucion }}<br>
      Estudiante: {{ proyecto.meta.estudiante }} · Docente: {{ proyecto.meta.docente }} · {{ proyecto.meta.fecha }}
    </footer>
  `,
};

createApp(App).mount("#app");
