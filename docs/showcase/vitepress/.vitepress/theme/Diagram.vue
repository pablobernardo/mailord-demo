<script setup lang="ts">
defineProps<{ src: string; alt: string; source: string }>()
</script>

<template>
  <figure class="static-diagram">
    <figcaption>Desplaza horizontalmente para ver el diagrama completo.</figcaption>
    <div
      class="diagram-scroll"
      role="region"
      aria-label="Diagrama con desplazamiento horizontal"
      tabindex="0"
    >
      <img :src="src" :alt="alt">
    </div>
    <details>
      <summary>Definición del diagrama</summary>
      <pre><code>{{ source }}</code></pre>
    </details>
  </figure>
</template>

<style scoped>
.static-diagram { margin: 1em 0; }
.diagram-scroll,
.static-diagram pre { overflow-x: auto; }
.diagram-scroll img { display: block; max-width: none; margin-inline: auto; }
.diagram-scroll:focus-visible { outline: 2px solid var(--vp-c-brand-1); outline-offset: 2px; }
</style>
