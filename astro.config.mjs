import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';

// Pages kept out of the sitemap (and marked noindex in their <head>).
const hidden = ['/brand/', '/apply/thanks/'];

export default defineConfig({
  site: 'https://www.artisfinishing.com',
  trailingSlash: 'always',
  integrations: [sitemap({ filter: (page) => !hidden.includes(new URL(page).pathname) })],
  vite: { plugins: [tailwindcss()] },
});
