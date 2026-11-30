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

- El orden, las carpetas del menú (autor → obra → nivel), los títulos mostrados, el tipo (insignia) y la serie se definen en `scripts/estructura.py`. Después de editarlo ejecuta `python3 scripts/aplicar_estructura.py`: reescribe solo el frontmatter (nunca el cuerpo), regenera `src/data/estructura.json`, los índices de sección, obra y carpeta, y la tabla `scripts/cambios-titulos.md`.
- El título original de WhatsApp se guarda en `tituloOriginal` y se muestra bajo el título. La cabecera de cada entrada muestra la ruta Autor › Obra › Nivel.
- Para comprobar que ningún cuerpo cambió respecto a un commit: `python3 scripts/verificar_cuerpos.py <commit>`.
- Las páginas de Conceptos y Diagramas siguen publicadas en sus URLs, pero no aparecen en el menú ni en la portada.

### Árbol del sitio

```
laboratorio-er.github.io/
├── Inicio
│   └── Bienvenida al canal
├── I. J. R. Kantor
│   ├── 📖 Obras
│   │   └── Manifiesto interconductista
│   ├── 📁 Conceptos del campo interconductual
│   │   ├── Campo interconductual (parte I)
│   │   ├── Función de estímulo y función de respuesta
│   │   ├── Medio de contacto
│   │   ├── Campo interconductual (parte II)
│   │   ├── Factores ambientales (contextuales)
│   │   ├── Límite de campo
│   │   ├── Historia interconductual, segmento posterior y evolución de estímulo
│   │   ├── Evento psicológico
│   │   ├── Segmento conductual
│   │   ├── Diferencias entre segmento conductual, historia interconductual y evento psicológico
│   │   └── Segmento siguiente
│   ├── 📁 Historia y filosofía
│   │   └── Dato histórico: Kantor y Aristóteles
│   └── 📁 Referencias
│       ├── Referencias
│       └── ¡Hola! Representación del segmento conductual
├── II. Temas
│   ├── 📁 Conceptos en la vida diaria
│   │   ├── ¿Y dónde está mi queso (reforzador)?
│   │   ├── El evento privado
│   │   ├── ¿Qué es el pensamiento?
│   │   ├── Eventos vs. constructos
│   │   └── El lenguaje como estímulo sustituto de la realidad
│   ├── 📁 Filosofía y ciencia
│   │   ├── La ineficiencia del dualismo y la inexistencia del mentalismo
│   │   ├── El mentalismo: el infinito y la mitologización
│   │   ├── Génesis de la ciencia (nivel 1: fundamentos)
│   │   ├── Génesis de la ciencia (nivel 2: marco)
│   │   ├── Génesis de la ciencia (nivel 3: práctica)
│   │   └── ¿Al no tener fórmulas, el interconductismo es sencillo?
│   └── 📁 Aplicaciones
│       ├── ¿Cómo se aplica el interconductismo?
│       ├── El liderazgo desde el interconductismo
│       ├── Artículo sobre liderazgo (enlace)
│       ├── Video de José Pachacama
│       ├── Noches de sangre (relato)
│       ├── ¿Qué es el duelo para el interconductismo?
│       └── La insustancialidad del amor
├── III. Análisis Contingencial
│   ├── 📖 Presentación de la obra
│   │   ├── Análisis Contingencial (AC): ¿la clave para una práctica psicológica científica?
│   │   └── Bibliografía que sustenta el Análisis Contingencial
│   ├── 📖 Pasos del método
│   │   ├── Paso 1. Análisis microcontingencial
│   │   │   └── Paso 1.5. Ejemplo de los elementos microcontingenciales
│   │   ├── Paso 2. Análisis macrocontingencial
│   │   │   ├── Paso 2.5.1. Ejemplo de los elementos macrocontingenciales
│   │   │   └── Paso 2.5.2. Ejemplo de la valoración con la matriz macrocontingencial
│   │   ├── Paso 3. Análisis de la génesis del comportamiento (problema)
│   │   │   ├── Paso 3.3. Comentario sobre la génesis
│   │   │   └── ¿Entonces cuál es la génesis del comportamiento?
│   │   ├── Paso 4. Análisis de soluciones
│   │   │   └── Paso 4.2. Ejemplo de la valoración con la matriz macrocontingencial
│   │   └── Paso 5. Selección, diseño, aplicación y evaluación de las estrategias de intervención
│   └── 📁 Notas del canal sobre la serie
│       ├── Interludio
│       ├── Paréntesis: el libro en mejor calidad
│       └── Estimada comunidad (cierre de la serie)
├── IV. Emilio Ribes
│   ├── 📁 Biografía
│   │   ├── Mini biografía de Emilio Ribes
│   │   └── Dato curioso sobre Emilio Ribes
│   ├── 📁 Antes de la obra: de Kantor a Ribes
│   │   ├── Actualizaciones conceptuales (parte I)
│   │   ├── Actualizaciones conceptuales (parte II)
│   │   ├── Actualizaciones conceptuales (parte III)
│   │   ├── Diagrama RB-1
│   │   ├── Diagrama RB-2
│   │   └── Ejemplo del diagrama (la ducha con toallitas húmedas)
│   ├── 📖 Obra: Teoría de la Psicología (TP)
│   │   ├── Teoría de la Psicología: plan de revisión
│   │   ├── Primer capítulo de Teoría de la Psicología
│   │   ├── La función lógica del medio de contacto
│   │   ├── 📁 Nivel 1. Marco fundacional
│   │   │   ├── Nivel 1 · Parte 1. Modelo interconductual (1 de 3)
│   │   │   ├── Nivel 1 · Parte 2. Modelo interconductual (2 de 3)
│   │   │   ├── Nivel 1 · Parte 3. Modelo interconductual (3 de 3)
│   │   │   ├── Nivel 1 · Parte 4. Interconducta: lo psicológico
│   │   │   ├── Nivel 1 · Parte 5. Contingencia de ocurrencia y de función
│   │   │   └── Nivel 1 · Parte 6. Desligamiento funcional
│   │   ├── 📁 Nivel 2. Categorías explicativas
│   │   │   ├── Nivel 2 · Parte 1. Las causas aristotélicas
│   │   │   ├── Nivel 2 · Parte 2. Actualización conceptual
│   │   │   └── Nivel 2, paso a paso: la mediación
│   │   ├── 📁 Nivel 3. Contactos funcionales
│   │   │   ├── Nivel 3 · Parte 1. Preámbulo
│   │   │   ├── Nivel 3 · Parte 2. Comportamiento biológico, ecológico y psicológico
│   │   │   ├── Nivel 3 · Parte 3. Contingencias de acoplamiento
│   │   │   │   ├── Acoplamiento: ejemplo laxo con animales
│   │   │   │   ├── Acoplamiento: ejemplo simple con comportamiento humano
│   │   │   │   └── Acoplamiento: ejemplo complejo con interacciones lingüísticas
│   │   │   ├── Nivel 3 · Parte 4. Contraste: condicionamiento clásico
│   │   │   ├── Nivel 3 · Parte 5. Contingencias de alteración
│   │   │   │   ├── Alteración: ejemplo laxo con animales
│   │   │   │   ├── Alteración: ejemplo simple con comportamiento humano
│   │   │   │   └── Alteración: ejemplo complejo con interacciones lingüísticas
│   │   │   ├── Nivel 3 · Parte 6. Contraste: condicionamiento operante
│   │   │   ├── Nivel 3 · Parte 7. Contacto de comparación
│   │   │   │   ├── Comparación: ejemplo laxo con animales
│   │   │   │   └── Comparación: ejemplo humano sin interacción lingüística
│   │   │   ├── Nivel 3 · Parte 8. Contraste: Gestalt, TMR y equivalencia de estímulos
│   │   │   ├── Nivel 3 · Parte 9. Contacto de extensión
│   │   │   │   └── Extensión: ejemplo
│   │   │   ├── Nivel 3 · Parte 10. Contacto de transformación
│   │   │   │   └── Transformación: ejemplo
│   │   │   ├── Aclaración sobre los contactos de extensión y transformación
│   │   │   ├── Nivel 3 · Parte 11. Contraste con extensión y transformación
│   │   │   └── Ejemplo final integrador
│   │   └── 📁 Nivel 4. Factores adicionales y medidas molares
│   │       ├── Nivel 4 · Parte 1. Factores adicionales que configuran el campo
│   │       ├── Nivel 4 · Parte 2. Dimensiones del campo
│   │       ├── Nivel 4 · Parte 3. Relación con los contactos funcionales
│   │       └── Nivel 4 · Parte 4. Capítulo extra: sentimientos morales y micro y macrocontingencias
│   ├── 📖 Obra: Teoría de la Psicología, Corolarios (TP2)
│   │   └── Libro: TP Corolarios (TP2)
│   ├── 📖 Obra: Teoría de la Psicología, Reflexiones últimas (TP3)
│   │   └── Libro: TP Reflexiones últimas (TP3)
│   └── 📁 Otras obras y papers de Ribes
│       └── Colección de papers y libros de Emilio Ribes
├── V. Josep Roca i Balasch
│   ├── 📁 Biografía
│   │   └── Mini biografía de Josep Roca i Balasch
│   ├── 📖 Ensayo: La Ciencia General
│   │   └── ¡Pero antes! El ensayo de la Ciencia General
│   ├── 📖 Obra: Psicología, una introducción teórica
│   │   ├── Libro: Psicología, una introducción teórica
│   │   ├── Psicología, una introducción teórica: plan de revisión
│   │   ├── 📁 Nivel 1. Clasificación de las ciencias
│   │   │   ├── Nivel 1 · Parte 1. Clasificación de las ciencias
│   │   │   └── Nivel 1 · Parte 2. Comentario para repasar
│   │   ├── Nivel 2. Conocimiento psicológico ordinario y psicología diferencial
│   │   ├── 📁 Nivel 3. Modelo de campo y taxonomía
│   │   │   ├── Nivel 3 · Parte 1. El modelo de campo
│   │   │   ├── Nivel 3 · Parte 2. Postulados explicativos del modelo de campo
│   │   │   ├── El cuadro, explicado de forma sencilla
│   │   │   └── Nivel 3 · Parte 3. Taxonomía funcional psicológica
│   │   └── Ejemplos didácticos
│   └── 📁 Otras obras de Roca
├── Avisos y cierre del canal
│   ├── 📁 Avisos
│   │   ├── Una disculpa: semana difícil
│   │   ├── Buenos días a todos (año nuevo)
│   │   ├── Disculpen todas las notificaciones
│   │   └── Una disculpa: permisos corregidos
│   └── 📁 Cierre
│       ├── Enlaces del canal
│       ├── Aporte de José Pachacama
│       ├── ¡Felicidades!
│       └── Sobre el canal
└── Anexos
    └── Imágenes y matrices de anexo
```

### Añadir la portada de una entrada

1. Copia la imagen (cuadrada, idealmente 1000×1000 o más) a `src/assets/portadas/`, por ejemplo `src/assets/portadas/campo-interconductual.jpg`.
2. En el frontmatter de la entrada agrega:

   ```yaml
   cover: "../../../assets/portadas/campo-interconductual.jpg"
   coverAlt: "Descripción breve de la imagen"
   ```

3. Listo: aparece en la cabecera de la entrada y como miniatura en el índice de su sección. (`coverEnCuerpo: true` solo se usa en las entradas cuya portada ya está como primera imagen del texto; no lo pongas en las nuevas.)
