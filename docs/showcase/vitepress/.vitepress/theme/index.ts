import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import Layout from '../../../Layout.vue'
import Diagram from './Diagram.vue'

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('Diagram', Diagram)
  },
} satisfies Theme
