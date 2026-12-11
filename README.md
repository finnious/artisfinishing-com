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

## Hosting (Cloudflare)

- DNS: artisfinishing.com is on Cloudflare (nameservers graham/priscilla.ns.cloudflare.com, set at Namecheap).
- Worker `artisfinishing` (Workers Builds, production branch `main`): build `npm run build`, deploy `npx wrangler deploy`.
  Custom domains: `www.artisfinishing.com` and `artisfinishing.com`. A Redirect Rule sends the root domain to www (301, path and query kept). Always Use HTTPS is on.
  Pushing any other branch creates a preview at `<branch>-artisfinishing.scott-971.workers.dev`.
- Worker `artisfinishing-old` (production branch `legacy`): the original 2025 page, archived at https://old.artisfinishing.com (noindex).
- The site used to be on GitHub Pages; that is no longer in the DNS path.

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
