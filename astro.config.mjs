// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// ---------------------------------------------------------------------------
// Publicación
// ---------------------------------------------------------------------------
// GitHub Pages (recomendado para empezar):
//   SITE = 'https://USUARIO.github.io'
//   BASE = '/laboratorio-er/'
// Cloudflare Pages (dominio *.pages.dev o dominio propio):
//   SITE = 'https://laboratorio-er.pages.dev'
//   BASE = '/'
// Puedes pasarlos como variables de entorno al hacer el build, por ejemplo:
//   SITE=https://tu-usuario.github.io BASE=/laboratorio-er/ npm run build
// El flujo de trabajo en .github/workflows/deploy.yml ya lo hace solo.
// ---------------------------------------------------------------------------
const site = process.env.SITE || 'https://USUARIO.github.io';
const base = process.env.BASE || '/laboratorio-er/';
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
			sidebar: [
				{ label: 'Inicio', items: [{ autogenerate: { directory: 'inicio' } }] },
				{ label: 'Conceptos', items: [{ autogenerate: { directory: 'conceptos' } }] },
				{ label: 'I. Kantor', items: [{ autogenerate: { directory: 'kantor' } }] },
				{ label: 'II. Temas', items: [{ autogenerate: { directory: 'temas' } }] },
				{
					label: 'III. Análisis Contingencial',
					items: [{ autogenerate: { directory: 'analisis-contingencial' } }],
				},
				{ label: 'IV. Ribes', items: [{ autogenerate: { directory: 'ribes' } }] },
				{ label: 'V. Roca', items: [{ autogenerate: { directory: 'roca' } }] },
				{ label: 'Cierre', items: [{ autogenerate: { directory: 'cierre' } }] },
				{ label: 'VI. Diagramas', items: [{ autogenerate: { directory: 'diagramas' } }] },
				{ label: 'Anexos', items: [{ autogenerate: { directory: 'anexos' } }] },
			],
		}),
	],
});
