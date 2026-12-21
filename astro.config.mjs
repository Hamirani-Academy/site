import { defineConfig } from 'astro/config';
import { site, reachable } from './src/data/site.js';
// Settings for the content are in src/data/site.js (one place). Nothing else needs editing for everyday changes.
if (site.live && !reachable) console.warn('Note: the site is live without a way to reach the school. The Register page says "Registration opens soon". Fill in registerUrl, email or whatsapp in src/data/site.js.');
export default defineConfig({ site: 'https://hamiraniacademy.com', trailingSlash: 'always', devToolbar: { enabled: false } });
