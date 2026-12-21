# Hamirani Academy: the website

The website of Hamirani Academy, an online French school (hamiraniacademy.com). Built with Astro as plain pages: no
database, no cookies, no tracking.

## Change what the site says

Everything the site says about the school is in **one file: `src/data/site.js`** (contact details, the registration
link, fees, durations, the batches). A value that is still `null` shows on the pages as "To be confirmed".
Set `live: true` there only when the site goes public; until then search engines are asked to stay away.
On the live site a value that is still missing is left out or reads "On request"; while there is
no way to reach the school (`registerUrl`, `email` or `whatsapp`) the Register page says "Registration opens soon".

## Pages

| Page | File |
|---|---|
| Home | `src/pages/index.astro` |
| Courses | `src/pages/courses.astro` |
| Schedule | `src/pages/schedule.astro` |
| About | `src/pages/about.astro` |
| Register | `src/pages/register.astro` |
| Privacy (a draft until a lawyer has read it) | `src/pages/privacy.astro` |

The frame around every page (header, footer, colours, fonts) is `src/layouts/Base.astro`.

## Run it on your computer

Needs Node 22. `npm install`, then `npm run dev` (shows the site at http://localhost:4321) or `npm run build`
(writes the finished site to `dist/`).

## Publish it

Cloudflare Pages, connected to this repository: build command `npm run build`, output folder `dist`.

## The logo

`brand/` holds the logo in every form, with a guide (`brand/README.md`). The copies the website uses are in `public/`.

## Fonts

Space Grotesk and Inter, both under the SIL Open Font License, served from the site itself (`public/fonts/`).
