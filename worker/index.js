// Handles POST /api/apply (the application form) and serves everything else from static assets.
// Each application is emailed via Cloudflare Email Routing (binding APPLY_EMAIL) to the address in the
// APPLY_NOTIFY_TO secret, from apply@artisfinishing.com, with Reply-To set to the applicant.
// Optional: APPLY_WEBHOOK_URL (+ APPLY_WEBHOOK_SECRET) also posts the application as JSON, e.g. to scripts/apply-webhook.gs.
import { EmailMessage } from 'cloudflare:email';

const REQUIRED = ['name', 'email', 'act', 'tour_regions', 'crowd_size', 'package', 'consent'];
const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
const FROM = 'apply@artisfinishing.com';
const PACKAGES = {
  'merch-table-method': 'The Merch Table Method ($297)',
  'meet-greet-and-eat': 'Meet, Greet & Eat ($997)',
  'fillet-of-the-month-club': 'Fillet of the Month Club ($4,997)',
  'not-sure': 'Not sure yet',
};
const LABELS = {
  name: 'Name', email: 'Email', phone: 'Phone', act: 'Band / artist', role: 'Plays', music_link: 'Music link',
  hometown: 'Home base', shows_per_year: 'Shows per year', crowd_size: 'Average crowd', tour_regions: 'Headed next',
  best_merch_night: 'Best merch night (shirts)', vehicle: 'Tour vehicle', power: 'Power in vehicle',
  cold_storage: 'Cold storage', package: 'Package', pounds_goal: 'Pounds per night (goal)', merch_gap: 'Merch table is missing',
  obstacle: 'Biggest obstacle', anything_else: 'Anything else', vegetarian_waitlist: 'Plant-Based Encore waitlist',
  consent: 'Privacy consent', submitted_at: 'Submitted (UTC)', country: 'Country',
};

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname !== '/api/apply' && url.pathname !== '/api/apply/') return env.ASSETS.fetch(request);
    if (request.method !== 'POST') return new Response('Method not allowed', { status: 405, headers: { Allow: 'POST' } });

    let form;
    try { form = await request.formData(); } catch { return go(url, '/apply/?error=1'); }

    // Honeypot: real people never fill the hidden "website" field.
    if (String(form.get('website') || '').trim()) return go(url, '/apply/thanks/');

    const data = {};
    for (const [k, v] of form.entries()) if (typeof v === 'string' && k !== 'website') data[k] = v.trim().slice(0, 4000);
    if (REQUIRED.some((k) => !data[k]) || !EMAIL.test(data.email)) return go(url, '/apply/?error=1');

    data.package = PACKAGES[data.package] || data.package;
    data.submitted_at = new Date().toISOString();
    data.country = request.cf?.country || '';

    const jobs = [];
    if (env.APPLY_EMAIL && env.APPLY_NOTIFY_TO) jobs.push(sendEmail(env, data));
    if (env.APPLY_WEBHOOK_URL) jobs.push(sendWebhook(env, data));
    if (!jobs.length) console.warn('No APPLY_NOTIFY_TO or APPLY_WEBHOOK_URL set; application only logged', JSON.stringify(data));
    ctx.waitUntil(Promise.all(jobs));
    return go(url, '/apply/thanks/');
  },
};

async function sendEmail(env, data) {
  try {
    const subject = `New Cold Chain application: ${data.act} - ${data.package}`;
    const body = Object.keys(LABELS).filter((k) => data[k]).map((k) => `${LABELS[k]}: ${data[k]}`).join('\n\n')
      + '\n\nReply to this email to answer the applicant directly.\n';
    const raw = mime({ to: env.APPLY_NOTIFY_TO, replyTo: data.email, subject, text: body });
    await env.APPLY_EMAIL.send(new EmailMessage(FROM, env.APPLY_NOTIFY_TO, raw));
  } catch (e) {
    console.error('apply email failed', e && e.message, JSON.stringify(data));
  }
}

async function sendWebhook(env, data) {
  try {
    const r = await fetch(env.APPLY_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ secret: env.APPLY_WEBHOOK_SECRET || '', ...data }),
    });
    if (!r.ok) console.error('apply webhook status', r.status);
  } catch (e) {
    console.error('apply webhook failed', e && e.message);
  }
}

function b64(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = '';
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}

function mime({ to, replyTo, subject, text }) {
  return [
    `From: ArtIsFinishing Applications <${FROM}>`,
    `To: <${to}>`,
    `Reply-To: <${replyTo}>`,
    `Subject: =?UTF-8?B?${b64(subject)}?=`,
    `Message-ID: <${crypto.randomUUID()}@artisfinishing.com>`,
    `Date: ${new Date().toUTCString()}`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: base64',
    '',
    b64(text).replace(/.{76}/g, '$&\r\n'),
  ].join('\r\n');
}

function go(url, path) {
  return Response.redirect(new URL(path, url).toString(), 303);
}
