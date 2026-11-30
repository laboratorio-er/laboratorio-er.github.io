// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import { readFileSync } from 'node:fs';

// Menú lateral generado desde src/data/estructura.json
// (lo produce scripts/aplicar_estructura.py a partir de scripts/estructura.py).
// Conceptos y Diagramas no aparecen aquí a propósito; sus páginas siguen existiendo.
const estructura = JSON.parse(
	readFileSync(new URL('./src/data/estructura.json', import.meta.url), 'utf8'),
);
const sidebar = estructura.map((s) => {
	const entradas = (g) => g.entradas.map((e) => ({ slug: e.slug, label: e.label }));
	if (s.grupos.length === 1) {
		return { label: s.label, collapsed: true, items: [{ slug: s.slug, label: 'Índice' }, ...entradas(s.grupos[0])] };
	}
	return {
		label: s.label,
		collapsed: true,
		items: [
			{ slug: s.slug, label: 'Índice de la sección' },
			...s.grupos.map((g) => ({
				label: g.label,
				collapsed: true,
				items: [{ slug: g.pagina, label: 'Presentación' }, ...entradas(g)],
			})),
		],
	};
});

// ---------------------------------------------------------------------------
// Publicación
// ---------------------------------------------------------------------------
// GitHub Pages (sitio de la organización, este repositorio):
//   SITE = 'https://laboratorio-er.github.io'
//   BASE = '/'
// Cloudflare Pages (dominio *.pages.dev o dominio propio):
//   SITE = 'https://laboratorio-er.pages.dev'
//   BASE = '/'
// Puedes pasarlos como variables de entorno al hacer el build, por ejemplo:
//   SITE=https://laboratorio-er.github.io BASE=/ npm run build
// El flujo de trabajo en .github/workflows/deploy.yml ya lo hace solo.
// ---------------------------------------------------------------------------
const site = process.env.SITE || 'https://laboratorio-er.github.io';
const base = process.env.BASE || '/';
const withBase = (path) =>
	`${base.replace(/\/+$/, '')}/${path.replace(/^\/+/, '')}`;

// https://astro.build/config
export default defineConfig({
	site,
	base,
	integrations: [
		starlight({
			title: 'Laboratorio E↔R',
			description:
				'Wiki de interconductismo: recopilación del canal de WhatsApp Laboratorio E<->R (Interconducteams).',
			logo: {
				src: './src/assets/brand/emblema-er.png',
				alt: 'Laboratorio E↔R',
				replacesTitle: false,
			},
			favicon: '/favicon.svg',
			head: [
				{
					tag: 'link',
					attrs: {
						rel: 'icon',
						href: withBase('favicon.png'),
						type: 'image/png',
						sizes: '64x64',
					},
				},
				{
					tag: 'link',
					attrs: { rel: 'apple-touch-icon', href: withBase('apple-touch-icon.png') },
				},
				{
					tag: 'meta',
					attrs: { name: 'theme-color', content: '#F3F0E4' },
				},
			],
			defaultLocale: 'root',
			locales: {
				root: { label: 'Español', lang: 'es-MX' },
			},
			social: [
				{
					icon: 'external',
					label: 'Canal de WhatsApp',
					href: 'https://whatsapp.com/channel/0029Vb6lhj5KWEKq7frFJz0J',
				},
			],
			customCss: ['./src/styles/custom.css'],
			editLink: undefined,
			pagination: true,
			credits: false,
			sidebar,
			components: { PageTitle: './src/components/PageTitle.astro' },
		}),
	],
});
