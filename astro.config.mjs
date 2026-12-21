import { defineConfig } from 'astro/config';
import { site, reachable } from './src/data/site.js';
// Settings for the content are in src/data/site.js (one place). Nothing else needs editing for everyday changes.
// The public site is not built while a student has no way to reach the school.
if (site.live && !reachable) throw new Error('Going live stopped. In src/data/site.js fill in at least one of: registerUrl, email, whatsapp.');
export default defineConfig({ site: 'https://hamiraniacademy.com', trailingSlash: 'always', devToolbar: { enabled: false } });
