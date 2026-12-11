# ArtIsFinishing

www.artisfinishing.com: Will Finney's Cold Chain Method™, the profitable system for touring musicians who sell frozen chicken on tour. A project of Creating Value LLC.

Built with [Astro](https://astro.build/) · Styling with [Tailwind CSS](https://tailwindcss.com/) · Hosted on [Cloudflare](https://cloudflare.com/)

## Run it

```
npm install
npm run dev       # http://localhost:4321
npm run build     # static site in dist/
npx wrangler dev  # site + the /api/apply form handler, locally
```

## Pages

| URL | What |
| --- | --- |
| `/` | Sales letter |
| `/the-system/` | The three packages + comparison table |
| `/the-dream/` | Aspirational quotes (not testimonials) + Dream Math calculator |
| `/about/` | About Will |
| `/faq/` | FAQ (with FAQPage schema) |
| `/apply/` → `/apply/thanks/` | Application form (no payment) |
| `/terms/`, `/privacy/` | Legal |
| `/brand/` | Brand style sheet + logo options (noindex, not linked) |

Content lives in `src/data/`: `tiers.ts` (packages and benefits), `dreams.ts`, `faq.ts`, `site.ts` (logo choice, email, nav).

## Hosting on Cloudflare (Workers + static assets)

1. Cloudflare dashboard → Workers & Pages → Create → Import a repository → `finnious/artisfinishing-com`.
2. Build command `npm run build`, deploy command `npx wrangler deploy`. Production branch: `main`.
3. Turn on preview URLs for non-production branches. The `redesign` branch then gets its own preview URL.
4. When the preview is approved: merge `redesign` into `main`, then in the Worker's Settings → Domains & Routes add `www.artisfinishing.com` and `artisfinishing.com` (redirect apex → www). This replaces the old GitHub Pages site. Turn off GitHub Pages in the repo settings afterwards.

## Application form

The form posts to `/api/apply` (`worker/index.js`), which validates it, drops spam (honeypot), then forwards it to a Google Apps Script web app that writes a row to a Google Sheet and emails will@artisfinishing.com. Setup steps are at the top of `scripts/apply-webhook.gs`. Until `APPLY_WEBHOOK_URL` is set, applications are only written to the Worker logs.

## Email

will@artisfinishing.com needs to exist before launch: add artisfinishing.com as a Google Workspace alias domain (same as drinkmemphisbeer.com) and create the address or alias.

## Images

- `design/src/will-*.png`: Will cutouts from the On Ramp shoot (polo recolored black).
- `npm run scenes` (Python + Playwright) renders the comic scenes, social cards (`public/og/`) and touch icon from `design/scenes.py`.
- Logos: `public/brand/logo-{a,b,c,d}-{mark,lockup}.svg`. Switch with `LOGO` in `src/data/site.ts`.

## House rules

- Deadpan. The site never admits the bit.
- No payment, no earnings promises, no invented customer testimonials. The Dream page is labeled as dreams.
- Realistic AI images are captioned "Illustration." No real festival, band or brand logos in images.
- Bands and festivals appear only as biography (Will's shows), never as endorsements.
- Food-safety and permit language stays sincere.
