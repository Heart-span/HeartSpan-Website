import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

/**
 * Team profiles: one Markdown file per person in src/content/team.
 * The file name becomes the profile URL, e.g. jane-smith.md → /team/jane-smith
 * Files starting with an underscore (like _TEMPLATE.md) are ignored.
 */
const team = defineCollection({
  loader: glob({ pattern: '**/[!_]*.md', base: './src/content/team' }),
  schema: ({ image }) =>
    z.object({
      /** Full name as it should appear, including title, e.g. "Dr Jane Smith" */
      name: z.string(),
      /** Job title, e.g. "Paediatric and adult cardiologist" */
      role: z.string(),
      /** Which heading the person appears under on the About page */
      group: z.enum(['cardiologists', 'specialists', 'cardiac-scientists', 'sonographers', 'nurses', 'medical', 'admin']),
      /** Post-nominals, e.g. "MBBS, FRACP" */
      qualifications: z.string().optional(),
      /** Ahpra registration number, if you want it shown (links to the public register) */
      ahpra: z.string().optional(),
      /** Photo in src/assets/team/, e.g. "../../assets/team/jane-smith.jpg" */
      photo: image().optional(),
      photoAlt: z.string().optional(),
      /** Clinical interests, shown as a list on the profile */
      interests: z.array(z.string()).default([]),
      languages: z.array(z.string()).default([]),
      /** Sort order within the group (lower first) */
      order: z.number().default(100),
      /** Set to true to hide the profile without deleting it */
      draft: z.boolean().default(false),
    }),
});

export const collections = { team };
