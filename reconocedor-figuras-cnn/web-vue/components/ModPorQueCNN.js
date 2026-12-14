/*
 * Módulo 3: ¿Por qué una red convolucional?
 */
const ModPorQueCNN = {
  name: "ModPorQueCNN",
  template: `
    <section class="modulo">
      <h2><span class="num">3</span> ¿Por qué una red convolucional?</h2>
      <p>Una red neuronal clásica trataría los 256 píxeles como números sueltos, perdiendo
      la noción de qué píxeles están juntos. Una <strong>red convolucional (CNN)</strong>
      desliza pequeños <em>filtros</em> sobre la imagen que aprenden a reaccionar ante
      <strong>bordes, esquinas y curvas</strong> —justo lo que diferencia una figura de
      otra— y luego combina esas señales para decidir la clase.</p>
      <p>Por eso la CNN es hoy el estándar para clasificación de imágenes: respeta la
      estructura espacial, reutiliza los mismos filtros en toda la imagen y tolera pequeños
      desplazamientos.</p>
      <p>
        <span class="pill">Filtros que detectan patrones</span>
        <span class="pill">Invariante a desplazamientos</span>
        <span class="pill">Estándar en visión por computador</span>
      </p>
    </section>
  `,
};
