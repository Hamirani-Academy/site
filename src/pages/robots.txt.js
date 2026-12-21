import { site } from '../data/site.js';
// While site.live is false (test address), search engines are asked to stay away.
export const GET = () => new Response(site.live ? 'User-agent: *\nAllow: /\n' : 'User-agent: *\nDisallow: /\n', { headers: { 'Content-Type': 'text/plain' } });
