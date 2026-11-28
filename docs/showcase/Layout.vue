<script setup lang="ts">
import DefaultTheme from 'vitepress/theme'
import { useRoute } from 'vitepress'
import { computed } from 'vue'
import links from './navigation.json'

const route = useRoute()
const section = computed(() => {
  if (/\/user-guide(?:\/|$)/.test(route.path)) return 'user'
  if (/\/developer-guide(?:\/|$)/.test(route.path)) return 'developer'
  return 'docs'
})
</script>

<template>
  <DefaultTheme.Layout>
    <template #nav-bar-content-after>
      <nav class="doc-showcase-nav" aria-label="Navegación del escaparate">
        <a
          v-for="link in links"
          :key="link.id"
          :href="'/mailord-demo/' + link.path"
          :target="link.path.startsWith('docs/') ? undefined : '_self'"
          :aria-current="section === link.id ? 'location' : undefined"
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
          :aria-current="section === link.id ? 'location' : undefined"
        >{{ link.label }}</a>
      </nav>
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
@media (min-width: 64rem) {
  .doc-showcase-nav { gap: .65rem; }
}
</style>
