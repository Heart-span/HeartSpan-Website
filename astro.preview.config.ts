import { defineConfig } from 'astro/config';

// Temporary GitHub Pages review build only. Never use this config for Cloudflare.
export default defineConfig({
  site: 'https://heart-span.github.io',
  base: '/HeartSpan-Website',
  output: 'static',
  outDir: './dist-preview',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
