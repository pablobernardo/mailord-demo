import{Ut as e,_t as t,et as n,it as r,ot as i,rt as a,xt as o}from"./chunks/framework.ljWn-RT_.js";import{n as s}from"./chunks/assets.DdkNLwSh.js";var c=`flowchart LR
    Store[Tienda] --> Connector[Conector PHP]
    Connector --> API[API de Mail Core]
    API --> Lists[Listas y suscripciones]
    API --> Campaigns[Campañas y mensajes]
    Campaigns --> Queue[Cola]
    Queue --> Delivery[Servidor SMTP configurable]
    Delivery --> Recipient[Destinatario]
    Recipient --> Tracking[Aperturas y clics]
    Tracking --> Events[Eventos de mensaje]
    DSN[Aviso de rebote] --> IMAP[IMAP]
    IMAP --> Raw[Mensaje original completo]
    Raw --> Ingestion[Ingesta y persistencia en Mail Core]
    Ingestion --> Correlation[Correlación con el mensaje saliente]
    Correlation --> Processing[Clasificación y acciones]
    Processing --> Events
    Processing --> Suppressions[Supresiones]
    Events --> Stats[Estadísticas]
`,l=JSON.parse(`{"title":"Arquitectura","description":"","frontmatter":{},"headers":[],"relativePath":"arquitectura.md","filePath":"arquitectura.md"}`),u=Object.assign({name:`arquitectura.md`},{setup(l){return(l,u)=>{let d=o(`Diagram`);return t(),a(`div`,null,[u[0]||=r("",6),i(d,{src:e(s),source:e(c),alt:`Arquitectura prevista: de la tienda al destinatario por Mail Core y SMTP; los rebotes se ingieren por IMAP y pueden dar lugar a supresiones.`},null,8,[`src`,`source`]),u[1]||=n(`p`,null,[n(`a`,{href:`./modelo-de-dominio.html`},`Ver el modelo de dominio`)],-1)])}}});export{l as __pageData,u as default};