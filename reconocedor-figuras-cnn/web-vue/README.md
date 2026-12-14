# Web explicativa en Vue 3 (modular)

Versión en **Vue.js 3 + JavaScript** de la explicación del proyecto, organizada en **módulos** (un componente Vue por sección del ejercicio).

## Cómo ejecutarla

No requiere instalar nada: Vue se carga desde un CDN.

- **Doble clic** en `index.html`, o
- Servirla localmente (recomendado, evita restricciones del navegador):
  ```bash
  # Python
  python3 -m http.server 8000
  # luego abre http://localhost:8000
  ```

> Nota: necesita conexión a internet la primera vez para descargar Vue desde el CDN (`unpkg.com`).

## Estructura (modular)

```
web-vue/
├── index.html          Punto de entrada: carga Vue, estilos y módulos
├── styles.css          Estilos
├── data.js             Datos del ejercicio (fuente única)
├── app.js              App raíz: registra componentes y controla la navegación
└── components/
    ├── AppHeader.js        Encabezado
    ├── ModuleNav.js        Navegación entre módulos
    ├── ModProblema.js      Módulo 1: el problema
    ├── ModDatos.js         Módulo 2: los datos de entrada
    ├── ModPorQueCNN.js     Módulo 3: por qué una CNN
    ├── ModArquitectura.js  Módulo 4: la arquitectura
    ├── ModEntrenamiento.js Módulo 5: entrenamiento y regularización
    ├── ModResultados.js    Módulo 6: resultados (curva en <canvas> + matriz)
    └── ModConclusiones.js  Módulo 7: conclusiones
```

## Conceptos de Vue utilizados

- **Componentes** independientes y reutilizables (uno por módulo).
- **Props** para pasar datos de la app raíz a cada módulo.
- **Eventos** (`$emit`) para que la navegación avise a la raíz qué módulo mostrar.
- **Render dinámico** con `<component :is="...">` y transiciones (`<transition>`).
- **Ciclo de vida** (`mounted`) para dibujar la curva de aprendizaje en un `<canvas>` con JavaScript.
- **Directivas** `v-for`, `v-if`, `:class`, `@click`.

Las métricas mostradas provienen de la ejecución real de `cnn_desde_cero.py`.
