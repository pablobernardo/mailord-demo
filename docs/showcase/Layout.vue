<script setup lang="ts">
import DefaultTheme from 'vitepress/theme'
import links from './navigation.json'
import footerContent from './footer.html?raw'

const logoUrl = '/mailord-demo/slides/mailord-logo-white.svg'
</script>

<template>
  <DefaultTheme.Layout>
    <template #nav-bar-title-before>
      <img class="mailord-nav-logo" :src="logoUrl" alt="Mailord · Inicio">
    </template>
    <template #nav-bar-content-after>
      <nav class="doc-showcase-nav" aria-label="Navegación del escaparate">
        <a
          v-for="link in links"
          :key="link.id"
          :href="'/mailord-demo/' + link.path"
          :target="link.path.startsWith('docs/') ? undefined : '_self'"
          :aria-current="link.id === 'docs' ? 'location' : undefined"
        >{{ link.label }}</a>
      </nav>
    </template>
    <template #nav-screen-content-before>
      <nav class="doc-showcase-mobile" aria-label="Navegación del escaparate">
        <a
          v-for="link in links"
          :key="link.id"
          :href="'/mailord-demo/' + link.path"
          :target="link.path.startsWith('docs/') ? undefined : '_self'"
          :aria-current="link.id === 'docs' ? 'location' : undefined"
        >{{ link.label }}</a>
      </nav>
    </template>
    <template #layout-bottom>
      <div class="doc-showcase-footer">
        <footer class="showcase-footer showcase-container" aria-label="Pie del escaparate" v-html="footerContent"></footer>
      </div>
    </template>
  </DefaultTheme.Layout>
</template>

<style>
:root.dark {
  --vp-c-bg: #17191a;
  --vp-c-bg-alt: #161819;
  --vp-c-bg-elv: #1a1d1f;
  --vp-c-bg-soft: #1a1d1f;
  --vp-c-divider: #33383c;
  --vp-c-text-1: #e6edf3;
  --vp-c-text-2: #8b949e;
  --vp-c-brand-1: #d7ff3f;
  --vp-c-brand-2: #d7ff3f;
  --vp-font-family-base: var(--showcase-sans);
  --vp-font-family-mono: var(--showcase-mono);
}
.mailord-nav-logo { display: block; width: 6.2rem; height: auto; }
.doc-showcase-nav { display: none; }
.doc-showcase-mobile { display: grid; }
.doc-showcase-nav a, .doc-showcase-mobile a {
  display: flex;
  align-items: center;
  min-height: 2.75rem;
  padding-inline: .42rem;
  color: var(--vp-c-text-1);
  text-decoration: none;
  font-weight: 600;
  font-size: .81rem;
  white-space: nowrap;
}
.doc-showcase-nav a:hover, .doc-showcase-mobile a:hover { color: var(--vp-c-brand-1); }
.doc-showcase-nav a[aria-current], .doc-showcase-mobile a[aria-current] {
  color: var(--vp-c-brand-1);
  text-decoration: underline;
  text-underline-offset: .42rem;
}
.doc-showcase-nav a:focus-visible, .doc-showcase-mobile a:focus-visible {
  outline: 2px solid var(--vp-c-brand-1);
  outline-offset: -2px;
}
.doc-showcase-mobile a { border-bottom: 1px solid var(--vp-c-divider); }
@media (min-width: 48rem) {
  .doc-showcase-nav { display: flex; gap: .15rem; }
}
@media (min-width: 960px) {
  .Layout:has(.VPSidebar) .doc-showcase-footer { padding-inline-start: var(--vp-sidebar-width); }
}
@media (min-width: 64rem) {
  .doc-showcase-nav { gap: .65rem; }
}
</style>
