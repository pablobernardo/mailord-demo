(() => {
  const schema = new URL('./openapi.yaml', window.location.href);

  SwaggerUIBundle({
    dom_id: '#swagger-ui',
    url: './openapi.yaml',
    supportedSubmitMethods: [],
    validatorUrl: null,
    queryConfigEnabled: false,
    tryItOutEnabled: false,
    persistAuthorization: false,
    docExpansion: 'list',
    deepLinking: true,
    requestInterceptor(request) {
      const method = (request.method ?? 'GET').toUpperCase();
      if (method !== 'GET' || new URL(request.url, location.href).href !== schema.href) {
        throw new Error('Esta referencia solo puede cargar el esquema OpenAPI local.');
      }
      return { ...request, method: 'GET', credentials: 'omit' };
    },
    plugins: [() => ({ components: { authorizeBtn: () => null } })],
  });
})();
