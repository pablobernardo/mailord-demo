import{Ut as e,_t as t,at as n,et as r,ot as i,rt as a,xt as o}from"./chunks/framework.ljWn-RT_.js";import{t as s}from"./chunks/assets.DdkNLwSh.js";var c=`erDiagram
    STORE ||--o{ DOMAIN : gestiona
    STORE ||--o{ SENDING_IDENTITY : gestiona
    STORE ||--o{ MAILING_LIST : gestiona
    MAILING_LIST ||--o{ SUBSCRIPTION : contiene
    CONTACT ||--o{ SUBSCRIPTION : tiene
    STORE ||--o{ CAMPAIGN : gestiona
    CAMPAIGN ||--o{ MESSAGE : genera
    CONTACT ||--o{ MESSAGE : recibe
    MESSAGE ||--o{ MESSAGE_EVENT : registra
    MESSAGE ||--o{ TRACKING_LINK : contiene
    MESSAGE ||--o| BOUNCE : puede_generar
`,l=JSON.parse(`{"title":"Modelo de dominio","description":"","frontmatter":{},"headers":[],"relativePath":"modelo-de-dominio.md","filePath":"modelo-de-dominio.md"}`),u=Object.assign({name:`modelo-de-dominio.md`},{setup(l){return(l,u)=>{let d=o(`Diagram`);return t(),a(`div`,null,[u[0]||=r(`h1`,{id:`modelo-de-dominio`,tabindex:`-1`},[n(`Modelo de dominio `),r(`a`,{class:`header-anchor`,href:`#modelo-de-dominio`,"aria-label":`Permalink to “Modelo de dominio”`},`​`)],-1),u[1]||=r(`p`,null,[n(`El modelo es un punto de partida, no un esquema de persistencia definitivo. La `),r(`strong`,null,`tienda`),n(` delimita el contexto de dominios, identidades de envío, listas y campañas. La `),r(`strong`,null,`suscripción`),n(` relaciona un contacto con una lista. Una `),r(`strong`,null,`campaña`),n(` genera mensajes individuales; cada mensaje puede registrar eventos y enlaces de seguimiento y se puede correlacionar con un rebote.`)],-1),i(d,{src:e(s),source:e(c),alt:`Modelo de dominio: la tienda agrupa dominios, identidades, listas y campañas; las suscripciones vinculan contactos con listas y las campañas generan mensajes.`},null,8,[`src`,`source`]),u[2]||=r(`p`,null,`Los nombres técnicos del diagrama corresponden a los conceptos del proyecto. Las relaciones se deben confirmar conforme evolucione la implementación.`,-1),u[3]||=r(`p`,null,[r(`a`,{href:`./arquitectura.html`},`Volver a la arquitectura`)],-1)])}}});export{l as __pageData,u as default};