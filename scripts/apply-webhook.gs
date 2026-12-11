/**
 * ArtIsFinishing application inbox (Google Apps Script).
 *
 * 1. Create a Google Sheet called "ArtIsFinishing Applications".
 * 2. Extensions > Apps Script. Paste this file. Set SECRET to a long random string.
 * 3. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone. Copy the URL.
 * 4. In Cloudflare (Worker "artisfinishing" > Settings > Variables and secrets) add:
 *      APPLY_WEBHOOK_URL    = the web-app URL
 *      APPLY_WEBHOOK_SECRET = the same SECRET
 * Every application then lands as a row in the "Applications" tab and as an email to NOTIFY.
 */
const SECRET = 'CHANGE-ME-to-a-long-random-string';
const NOTIFY = 'will@artisfinishing.com';

function doPost(e) {
  const d = JSON.parse(e.postData.contents || '{}');
  if (d.secret !== SECRET) return ContentService.createTextOutput('forbidden');
  delete d.secret;

  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sh = ss.getSheetByName('Applications') || ss.insertSheet('Applications');
  const headers = sh.getLastRow() ? sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0] : [];
  Object.keys(d).forEach((k) => { if (!headers.includes(k)) headers.push(k); });
  sh.getRange(1, 1, 1, headers.length).setValues([headers]).setFontWeight('bold');
  sh.appendRow(headers.map((h) => (d[h] === undefined ? '' : d[h])));

  MailApp.sendEmail({
    to: NOTIFY,
    replyTo: d.email,
    subject: 'New Cold Chain application: ' + (d.act || d.name),
    body: Object.keys(d).map((k) => k + ': ' + d[k]).join('\n'),
  });
  return ContentService.createTextOutput('ok');
}
