// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { SITE } from './src/config/site';

// https://docs.astro.build/en/reference/configuration-reference/
export default defineConfig({
  // Canonical production URL. Used for the sitemap, canonical tags and
  // structured data. Change it in src/config/site.ts, not here.
  site: SITE.url,
  trailingSlash: 'never',
  build: {
    // /about.html → served as /about, which pairs with trailingSlash: 'never'
    format: 'file',
  },
  // Controlled launch: publish only the homepage in the sitemap.
  // Other pages remain accessible but carry a noindex meta tag.
  integrations: [sitemap({ filter: (page) => new URL(page).pathname === '/' })],
});
