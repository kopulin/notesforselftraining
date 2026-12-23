import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import HomePortal from './components/HomePortal.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('HomePortal', HomePortal)
  }
} satisfies Theme
