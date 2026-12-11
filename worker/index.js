// Handles POST /api/apply (the application form) and serves everything else from static assets.
const REQUIRED = ['name', 'email', 'act', 'tour_regions', 'crowd_size', 'package', 'consent'];
const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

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

    data.submitted_at = new Date().toISOString();
    data.country = request.cf?.country || '';

    if (env.APPLY_WEBHOOK_URL) {
      const send = fetch(env.APPLY_WEBHOOK_URL, {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ secret: env.APPLY_WEBHOOK_SECRET || '', ...data }),
      }).then((r) => { if (!r.ok) console.error('apply webhook status', r.status); })
        .catch((e) => console.error('apply webhook failed', e));
      ctx.waitUntil(send);
    } else {
      console.warn('APPLY_WEBHOOK_URL not set; application only logged', JSON.stringify(data));
    }
    return go(url, '/apply/thanks/');
  },
};

function go(url, path) {
  return Response.redirect(new URL(path, url).toString(), 303);
}
