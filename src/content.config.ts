import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

/**
 * Services: one Markdown file per service in src/content/services.
 * The file name becomes the URL, e.g. echocardiography.md → /services/echocardiography
 */
const services = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/services' }),
  schema: z.object({
    title: z.string(),
    // One or two sentences, shown on cards and used as the meta description.
    summary: z.string().max(170),
    audience: z.enum(['paediatric', 'adult', 'all-ages']),
    order: z.number().default(100),
    draft: z.boolean().default(false),
  }),
});

export const collections = { services };
