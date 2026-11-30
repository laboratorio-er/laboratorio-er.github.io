# Laboratorio E&lt;-&gt;R

Wiki en español (es-MX) con la recopilación del canal de WhatsApp [Laboratorio E&lt;-&gt;R (Interconducteams)](https://whatsapp.com/channel/0029Vb6lhj5KWEKq7frFJz0J). Está hecho con [Astro](https://astro.build/) y [Starlight](https://starlight.astro.build/).

Los textos se reproducen tal como se publicaron en el canal, sin resumir ni reescribir.

## Cómo correrlo en local

Necesitas [Node.js](https://nodejs.org/) 22 o superior.

```bash
npm install
npm run dev
```

El sitio queda en `http://localhost:4321/laboratorio-er/` (la ruta incluye `/laboratorio-er/` porque está preparado para GitHub Pages).

Para generar la versión de producción y previsualizarla:

```bash
npm run build
npm run preview
```

## Cómo publicarlo (gratis)

El proyecto es un sitio estático. Puedes subirlo a **GitHub Pages** o **Cloudflare Pages**.

### GitHub Pages

1. Crea un repositorio (por ejemplo `laboratorio-er`) y súbelo. Aún no hace falta un dominio.
2. En el repositorio, ve a *Settings → Pages* y elige **GitHub Actions** como fuente.
3. El flujo de trabajo `.github/workflows/deploy.yml` construye y publica en cada push a `main`.
4. La dirección queda como `https://TU-USUARIO.github.io/laboratorio-er/`.

Si el repositorio no se llama `laboratorio-er`, cambia la variable `BASE` en `astro.config.mjs` o al construir (el flujo de trabajo ya usa el nombre del repositorio).

### Cloudflare Pages

1. Conecta el mismo repositorio en Cloudflare Pages.
2. Comando de build: `npm run build`. Directorio de salida: `dist`.
3. Define las variables de entorno `SITE=https://laboratorio-er.pages.dev` y `BASE=/`.

Un dominio propio (por ejemplo `laboratorioer.com`) se puede conectar después a cualquiera de los dos.

## Contenido

Las publicaciones están en `src/content/docs/`, agrupadas por sección. Las imágenes del canal están en `src/assets/imagenes/`. El logotipo, el banner oficial y la mascota están en `src/assets/brand/`; las portadas de las entradas, en `src/assets/portadas/`. El script `scripts/extraer_pdf.py` sirve para volver a extraer el texto del PDF de la recopilación; no hace falta ejecutarlo para construir el sitio.
