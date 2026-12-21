import { defineConfig } from 'astro/config';
// Settings for the content are in src/data/site.js (one place). Nothing else needs editing for everyday changes.
export default defineConfig({ site: 'https://hamiraniacademy.com', trailingSlash: 'always', devToolbar: { enabled: false } });
