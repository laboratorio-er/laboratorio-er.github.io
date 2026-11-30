# Laboratorio E&lt;-&gt;R

Wiki en español (es-MX) con la recopilación del canal de WhatsApp [Laboratorio E&lt;-&gt;R (Interconducteams)](https://whatsapp.com/channel/0029Vb6lhj5KWEKq7frFJz0J). Está hecho con [Astro](https://astro.build/) y [Starlight](https://starlight.astro.build/).

Los textos se reproducen tal como se publicaron en el canal, sin resumir ni reescribir.

## Cómo correrlo en local

Necesitas [Node.js](https://nodejs.org/) 22 o superior.

```bash
npm install
npm run dev
```

El sitio queda en `http://localhost:4321/`.

Para generar la versión de producción y previsualizarla:

```bash
npm run build
npm run preview
```

## Cómo publicarlo (gratis)

El proyecto es un sitio estático. Puedes subirlo a **GitHub Pages** o **Cloudflare Pages**.

### GitHub Pages

El sitio público está en **[https://laboratorio-er.github.io/](https://laboratorio-er.github.io/)**, a partir del repositorio [`laboratorio-er/laboratorio-er.github.io`](https://github.com/laboratorio-er/laboratorio-er.github.io).

El flujo de trabajo `.github/workflows/deploy.yml` construye y publica en cada push a `main`, con GitHub Actions como fuente de Pages. El `site` es `https://laboratorio-er.github.io` y el `base` es `/`.

### Cloudflare Pages

1. Conecta el mismo repositorio en Cloudflare Pages.
2. Comando de build: `npm run build`. Directorio de salida: `dist`.
3. Define las variables de entorno `SITE=https://laboratorio-er.pages.dev` y `BASE=/`.

Un dominio propio (por ejemplo `laboratorioer.com`) se puede conectar después a cualquiera de los dos.

## Contenido

Las publicaciones están en `src/content/docs/`, agrupadas por sección. Las imágenes del canal están en `src/assets/imagenes/`. El logotipo, el banner oficial y la mascota están en `src/assets/brand/`; las portadas de las entradas, en `src/assets/portadas/`. El script `scripts/extraer_pdf.py` sirve para volver a extraer el texto del PDF de la recopilación; no hace falta ejecutarlo para construir el sitio.

## Estructura, títulos y portadas

- El orden, los subgrupos del menú, los títulos mostrados, el tipo (insignia) y la serie de cada publicación se definen en `scripts/estructura.py`. Después de editarlo ejecuta `python3 scripts/aplicar_estructura.py`: reescribe solo el frontmatter (nunca el cuerpo), regenera `src/data/estructura.json`, los índices de sección y subgrupo y la tabla `scripts/cambios-titulos.md`.
- El título original de WhatsApp se guarda en `tituloOriginal` y se muestra bajo el título.
- Para comprobar que ningún cuerpo cambió respecto a un commit: `python3 scripts/verificar_cuerpos.py <commit>`.
- Las páginas de Conceptos y Diagramas siguen publicadas en sus URLs, pero no aparecen en el menú ni en la portada.

### Añadir la portada de una entrada

1. Copia la imagen (cuadrada, idealmente 1000×1000 o más) a `src/assets/portadas/`, por ejemplo `src/assets/portadas/campo-interconductual.jpg`.
2. En el frontmatter de la entrada agrega:

   ```yaml
   cover: "../../../assets/portadas/campo-interconductual.jpg"
   coverAlt: "Descripción breve de la imagen"
   ```

3. Listo: aparece en la cabecera de la entrada y como miniatura en el índice de su sección. (`coverEnCuerpo: true` solo se usa en las entradas cuya portada ya está como primera imagen del texto; no lo pongas en las nuevas.)
