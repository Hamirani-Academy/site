# Hamirani Academy: the logo

The logo of Hamirani Academy, with the slogan **Masti ki Pathshala, à la française**. Every logo exists with and without the
slogan; the files with it have `-slogan` in the name.

## The idea
In French a liaison joins two words into one sound. Two dots (a teacher and a student, in the blue and red of the French
flag, with the white of the page between them) are joined by the liaison arc. It also reads as a smile.

## Colours
| Name | Value | Used for |
|---|---|---|
| French blue | `#0055A4` | left dot, arc |
| French red | `#EF4135` | right dot |
| Navy | `#0B1F4B` | the name; dark backgrounds |
| Light blue | `#6AA6F5` | left dot and arc on a dark background |
| Light red | `#FF5A4E` | right dot on a dark background |
| White | `#FFFFFF` | backgrounds; the one-colour logo on a colour |

## The name
"Hamirani Academy" in Space Grotesk Bold (open licence, `FONT-LICENCE-OFL.txt`). In every file the letters are drawn
shapes, so no font has to be installed. For website text use Space Grotesk for headings and Inter for body text.

## Which file for what
| Need | File |
|---|---|
| Website header | `svg/logo-horizontal.svg` (dark header: `svg/logo-horizontal-on-dark.svg`) |
| Square places (profile, poster top) | `svg/logo-stacked.svg` |
| With the slogan (website header, posters, social media) | `svg/logo-horizontal-slogan.svg`, `svg/logo-stacked-slogan.svg` and their `-on-dark`, `-navy`, `-white` versions; pictures in `png/`; link preview `web/share-slogan.png` |
| The mark alone | `svg/mark.svg` |
| One colour (certificate, stamp, fax, engraving) | `svg/*-navy.svg`; on a coloured or dark background `svg/*-white.svg` |
| Browser tab | `web/favicon.svg`, `web/favicon.ico`, `web/favicon-16.png`, `web/favicon-32.png` (a bolder drawing for small sizes) |
| Phone home screen, web app | `web/apple-touch-icon.png` (180), `web/icon-192.png`, `web/icon-512.png` |
| Link preview on WhatsApp and social media | `web/share.png` (1200 x 630) |
| Social profile picture | `png/profile-picture.png`, `png/profile-picture-on-dark.png` (1024, safe inside a circle) |
| Documents, slides, e-mail signature | `png/logo-horizontal.png`, `png/logo-stacked.png` (transparent background) |

## Rules of use
- Keep clear space around the logo of at least the width of one dot.
- The slogan is set in Space Grotesk Medium, exactly as wide as the name. With the slogan the smallest size is 240 px wide (60 mm in print); below that use the logo without it. Formal papers (certificates, invoices): without the slogan.
- Smallest sizes: the horizontal logo 120 px wide (30 mm in print); below that use the mark alone; at 32 px and below use the favicon files.
- Blue dot left, red dot right, always. Do not recolour, stretch, tilt, outline or add a shadow.
- On photos or busy backgrounds use the white one-colour logo on a navy panel.

## To build again
`build-logo.py <SpaceGrotesk variable font .ttf> <output folder>` (needs fontTools, `rsvg-convert` and ImageMagick). Colours, name
and proportions are at the top of the script.
