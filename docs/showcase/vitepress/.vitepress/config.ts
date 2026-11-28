import { defineConfig } from 'vitepress'

export default defineConfig({
  srcDir: 'pages',
  base: '/mailord-demo/docs/',
  lang: 'es',
  title: 'Mailord · Documentación del TFM',
  description: 'Diseño, evidencia local y límites del proyecto Mailord.',
  head: [['link', { rel: 'stylesheet', href: '/mailord-demo/assets/showcase.css' }]],
  appearance: 'force-dark',
  cleanUrls: false,
  vite: { resolve: { dedupe: ['vitepress', 'vue'] } },
  themeConfig: {
    siteTitle: false,
    logoLink: { link: '/mailord-demo/', target: '_self' },
    mobileMenuLabel: 'Navegación del escaparate',
    sidebar: [
      {
        text: 'Evaluación y recorridos',
        items: [
          { text: 'Guía de evaluación', link: '/guia-de-evaluacion' },
          { text: 'Alta en una tienda', link: '/recorrido-alta' },
          { text: 'Campaña en Mailpit', link: '/recorrido-campana' },
        ],
      },
      {
        text: 'Guía de usuario',
        items: [
          { text: 'Índice de usuario', link: '/user-guide/' },
          { text: 'Acceso y tiendas', link: '/user-guide/acceso-y-tiendas' },
          { text: 'Listas, remitentes y bajas', link: '/user-guide/listas-remitentes-y-bajas' },
          { text: 'Campañas y Mailpit', link: '/user-guide/campanas-y-mailpit' },
        ],
      },
      {
        text: 'Guía de desarrollo',
        items: [
          { text: 'Índice de desarrollo', link: '/developer-guide/' },
          { text: 'Identidad y ámbito', link: '/developer-guide/identidad-y-ambito' },
          { text: 'Alta por contrato', link: '/developer-guide/alta-por-contrato' },
          { text: 'Consentimiento y verificación', link: '/developer-guide/consentimiento-y-verificacion' },
        ],
      },
      {
        text: 'Diseño y estado',
        items: [
          { text: 'Problema y propuesta', link: '/proyecto' },
          { text: 'Arquitectura', link: '/arquitectura' },
          { text: 'Modelo de dominio', link: '/modelo-de-dominio' },
          { text: 'Hitos verificados', link: '/hitos-verificados' },
          { text: 'Límites y evolución', link: '/hoja-de-ruta' },
        ],
      },
    ],
    outline: { label: 'En esta página' },
    docFooter: { prev: 'Anterior', next: 'Siguiente' },
    returnToTopLabel: 'Volver arriba',
    sidebarMenuLabel: 'Menú',
    darkModeSwitchLabel: 'Apariencia',
    skipToContentLabel: 'Saltar al contenido',
    notFound: {
      title: 'Página no encontrada',
      quote: 'La página solicitada no existe.',
      linkLabel: 'Volver a la documentación',
      linkText: 'Volver a la documentación',
    },
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: 'Buscar', buttonAriaLabel: 'Buscar en la documentación' },
          modal: {
            displayDetails: 'Mostrar detalles',
            resetButtonTitle: 'Borrar la búsqueda',
            backButtonTitle: 'Cerrar la búsqueda',
            noResultsText: 'No hay resultados para',
            footer: {
              selectText: 'para seleccionar',
              selectKeyAriaLabel: 'Intro',
              navigateText: 'para navegar',
              navigateUpKeyAriaLabel: 'Flecha arriba',
              navigateDownKeyAriaLabel: 'Flecha abajo',
              closeText: 'para cerrar',
              closeKeyAriaLabel: 'Escape',
            },
          },
        },
      },
    },
  },
})
