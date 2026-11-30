import { defineCollection, z } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

// Campos propios del wiki (todos opcionales):
// - tituloOriginal: título tal cual se publicó en WhatsApp.
// - tipo: insignia (Concepto, Libro, Historia, Comentario, Ejemplo, Paso…).
// - serie / numero / total: posición dentro de una serie.
// - seccion / grupo / migas: sección, carpeta y ruta Autor › Obra › Nivel.
// - cover: portada de la entrada (ruta relativa a la imagen en src/assets/portadas/).
// - coverAlt: texto alternativo de la portada.
// - coverEnCuerpo: true si la portada ya va como primera imagen del cuerpo.
export const collections = {
	docs: defineCollection({
		loader: docsLoader(),
		schema: docsSchema({
			extend: ({ image }) =>
				z.object({
					tituloOriginal: z.string().optional(),
					tipo: z.string().optional(),
					serie: z.string().optional(),
					numero: z.number().optional(),
					total: z.number().optional(),
					seccion: z.string().optional(),
					grupo: z.string().optional(),
					migas: z.array(z.object({ label: z.string(), slug: z.string() })).optional(),
					cover: image().optional(),
					coverAlt: z.string().optional(),
					coverEnCuerpo: z.boolean().optional(),
				}),
		}),
	}),
};
