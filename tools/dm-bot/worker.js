// PM Unfiltered comment-to-DM bot (followers only) — Cloudflare Worker, free plan.
//
// Flow
//   1. Every minute (cron) the bot checks your latest Reels for new comments (no comment webhooks needed).
//      A comment containing the keyword (e.g. "PM") gets a public reply + ONE private-reply DM with a button.
//   2. The person taps the button (or types PM / FOLLOWED). That message arrives via the messages webhook,
//      which also gives Instagram the consent needed to look up whether they follow you.
//   3. Follows  -> DM with the guide link.   Doesn't follow -> "follow first" DM + "I followed" button.
//
// Bindings (Cloudflare dashboard -> Worker -> Settings):
//   KV namespace binding:  BOT
//   Secrets:  IG_TOKEN (long-lived Instagram User token), IG_APP_SECRET, VERIFY_TOKEN
//   Variables: GUIDE_URL, IG_USERNAME (e.g. pmunfiltered.in), KEYWORDS (default "pm,playbook"), API_VERSION (default v26.0)

const DEFAULTS = { API_VERSION: 'v26.0', KEYWORDS: 'pm,playbook', MEDIA_TO_WATCH: 8 };
const BTN_GET = 'GET_PLAYBOOK';
const BTN_FOLLOWED = 'I_FOLLOWED';

const PUBLIC_REPLIES = [
  'Sent! Check your DMs 📩',
  'Playbook on its way, future PM 🚀',
  'Done, check your inbox 📬',
  'Sent to your DMs. Step 1 starts tonight 💪',
  'Check your DMs 😎',
];

const MSG = {
  opener: () => 'Hey! Your free College to PM Playbook is ready 📘\nTap the button below and I\'ll send it right here.',
  openerNoButton: () => 'Hey! Your free College to PM Playbook is ready 📘\nReply PM here and I\'ll send it.',
  guide: (url) => `Here's your College to PM Playbook 🎉\n${url}\n\nStart with Step 1 tonight, it takes 15 minutes. New step every day on the page.`,
  followFirst: (u) => `Almost there! The playbook is for followers only 🙏\nFollow @${u}, then tap "I followed" below.`,
  stillNot: (u) => `Hmm, I can't see the follow yet. Follow @${u}, wait a few seconds, then tap "I followed" again.`,
  already: (url) => `You already have it 😄 Here it is again:\n${url}`,
};

// ---------------------------------------------------------------- helpers
const cfg = (env) => ({ ...DEFAULTS, ...Object.fromEntries(Object.entries(env).filter(([, v]) => typeof v === 'string')) });

export function matchesKeyword(text, keywords) {
  if (!text) return false;
  const kws = keywords.split(',').map((k) => k.trim().toLowerCase()).filter(Boolean);
  const clean = text.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, ' ').trim();
  const words = clean.split(/\s+/).filter(Boolean);
  // long keywords (e.g. "playbook") match anywhere; short ones (e.g. "pm") only in short comments
  for (const k of kws) {
    if (k.length >= 5 && clean.includes(k)) return true;
    if (words.includes(k) && words.length <= 4) return true;
  }
  return false;
}

async function hmacHex(secret, body) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(body));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

function makeApi(env, fetchFn = fetch) {
  const c = cfg(env);
  const base = `https://graph.instagram.com/${c.API_VERSION}`;
  const token = async () => (await env.BOT.get('token')) || env.IG_TOKEN;
  const call = async (method, path, body, query = {}) => {
    const t = await token();
    const qs = new URLSearchParams(query).toString();
    const res = await fetchFn(`${base}${path}${qs ? '?' + qs : ''}`, {
      method,
      headers: { Authorization: `Bearer ${t}`, 'Content-Type': 'application/json' },
      body: body ? JSON.stringify(body) : undefined,
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok || data.error) {
      const e = new Error(`IG ${method} ${path} ${res.status}: ${JSON.stringify(data.error || data).slice(0, 300)}`);
      e.data = data; throw e;
    }
    return data;
  };
  return {
    me: () => call('GET', '/me', null, { fields: 'user_id,username' }),
    recentMedia: (n) => call('GET', '/me/media', null, { fields: 'id,comments_count,timestamp', limit: String(n) }),
    comments: (mediaId) => call('GET', `/${mediaId}/comments`, null, { fields: 'id,text,timestamp,from,username', limit: '50' }),
    replyToComment: (commentId, message) => call('POST', `/${commentId}/replies`, { message }),
    privateReply: (commentId, message) => call('POST', '/me/messages', { recipient: { comment_id: commentId }, message }),
    send: (igsid, message) => call('POST', '/me/messages', { recipient: { id: igsid }, message }),
    profile: (igsid) => call('GET', `/${igsid}`, null, { fields: 'username,is_user_follow_business' }),
    refreshToken: async () => {
      const t = await token();
      const res = await fetchFn(`https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=${encodeURIComponent(t)}`);
      const d = await res.json(); if (!d.access_token) throw new Error('refresh failed: ' + JSON.stringify(d).slice(0, 200));
      await env.BOT.put('token', d.access_token); return d.expires_in;
    },
  };
}

async function log(env, line) {
  // keep a small rolling log in KV for debugging (visible at /status)
  const prev = JSON.parse((await env.BOT.get('log')) || '[]');
  prev.unshift(`${new Date().toISOString()} ${line}`);
  await env.BOT.put('log', JSON.stringify(prev.slice(0, 40)));
}

async function bump(env, key) {
  const s = JSON.parse((await env.BOT.get('stats')) || '{}');
  s[key] = (s[key] || 0) + 1; await env.BOT.put('stats', JSON.stringify(s));
}

// ---------------------------------------------------------------- comment polling
export async function pollComments(env, api) {
  const c = cfg(env);
  let started = await env.BOT.get('startedAt');
  if (!started) { started = new Date().toISOString(); await env.BOT.put('startedAt', started); }
  const self = (c.IG_USERNAME || '').toLowerCase();
  const media = (await api.recentMedia(c.MEDIA_TO_WATCH)).data || [];
  let handled = 0;
  for (const m of media) {
    const countKey = `mc:${m.id}`;
    const prevCount = await env.BOT.get(countKey);
    if (prevCount !== null && Number(prevCount) === Number(m.comments_count)) continue; // nothing new
    if (!m.comments_count) { await env.BOT.put(countKey, '0'); continue; }
    const list = (await api.comments(m.id)).data || [];
    for (const cm of list) {
      if (cm.timestamp && cm.timestamp < started) continue;                       // never DM comments from before the bot went live
      if (cm.timestamp && Date.now() - Date.parse(cm.timestamp) > 6.5 * 864e5) continue; // private replies only within 7 days
      const who = (cm.from?.username || cm.username || '').toLowerCase();
      if (who && who === self) continue;
      if (await env.BOT.get(`seen:${cm.id}`)) continue;
      await env.BOT.put(`seen:${cm.id}`, '1', { expirationTtl: 14 * 86400 });
      if (!matchesKeyword(cm.text, c.KEYWORDS)) continue;
      await handleKeywordComment(env, api, cm);
      handled++;
    }
    await env.BOT.put(countKey, String(m.comments_count));
  }
  return handled;
}

export async function handleKeywordComment(env, api, cm) {
  const reply = PUBLIC_REPLIES[Math.floor(Math.random() * PUBLIC_REPLIES.length)];
  try { await api.replyToComment(cm.id, reply); } catch (e) { await log(env, 'public reply failed: ' + e.message); }
  try {
    await api.privateReply(cm.id, { text: MSG.opener(), quick_replies: [{ content_type: 'text', title: 'Send the playbook', payload: BTN_GET }] });
  } catch (e) {
    // quick replies may not be allowed on a private reply: fall back to plain text
    await log(env, 'private reply w/ button failed, retrying plain: ' + e.message);
    await api.privateReply(cm.id, { text: MSG.openerNoButton() });
  }
  await bump(env, 'comments');
  await log(env, `DM opener -> @${cm.from?.username || cm.username || '?'} (comment ${cm.id})`);
}

// ---------------------------------------------------------------- incoming DMs (messages webhook)
export async function handleMessaging(env, api, ev) {
  const c = cfg(env);
  if (!ev.message || ev.message.is_echo) return 'ignored';
  const igsid = ev.sender?.id; if (!igsid) return 'ignored';
  const payload = ev.message.quick_reply?.payload;
  const text = (ev.message.text || '').trim().toLowerCase();
  if (text.includes('delete my data')) {
    await env.BOT.delete(`user:${igsid}`);
    await api.send(igsid, { text: 'Done. Your record has been deleted.' });
    await log(env, `data deleted for ${igsid}`);
    return 'deleted';
  }
  const wants = payload === BTN_GET || payload === BTN_FOLLOWED || /^(pm|playbook|followed|i followed|done|send)\b/.test(text);
  if (!wants) return 'ignored';

  const userKey = `user:${igsid}`;
  const user = JSON.parse((await env.BOT.get(userKey)) || '{}');
  if (user.sent) { await api.send(igsid, { text: MSG.already(c.GUIDE_URL) }); return 'resent'; }

  let follows = false;
  try { follows = !!(await api.profile(igsid)).is_user_follow_business; }
  catch (e) { await log(env, 'profile lookup failed: ' + e.message); }

  if (follows) {
    await api.send(igsid, { text: MSG.guide(c.GUIDE_URL) });
    await env.BOT.put(userKey, JSON.stringify({ sent: new Date().toISOString() }));
    await bump(env, 'guides_sent');
    await log(env, `guide sent -> ${igsid}`);
    return 'sent';
  }
  const asked = (user.asked || 0) + 1;
  await api.send(igsid, {
    text: asked > 1 ? MSG.stillNot(c.IG_USERNAME) : MSG.followFirst(c.IG_USERNAME),
    quick_replies: [{ content_type: 'text', title: 'I followed ✅', payload: BTN_FOLLOWED }],
  });
  await env.BOT.put(userKey, JSON.stringify({ asked }), { expirationTtl: 30 * 86400 });
  await bump(env, 'follow_asks');
  return 'asked_to_follow';
}

// ---------------------------------------------------------------- pages
const PRIVACY = `<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>PM Unfiltered — Privacy</title>
<body style="font-family:system-ui;max-width:680px;margin:40px auto;padding:0 20px;line-height:1.6;color:#0F1B2D">
<h1>Privacy policy — PM Unfiltered DM bot</h1>
<p>This bot is run by the Instagram account @pmunfiltered.in to send a free guide to people who ask for it in a comment or DM.</p>
<h2>What we use</h2><p>Your Instagram-scoped ID, username, the text of your comment or message, and whether you follow @pmunfiltered.in. We use this only to send you the guide and to avoid sending it twice.</p>
<h2>What we keep</h2><p>A record that the guide was sent (your Instagram-scoped ID and a date). Comment IDs we've processed are deleted automatically after 14 days. We don't sell or share your data, and we don't use it for ads.</p>
<h2>Deleting your data</h2><p>Send "DELETE MY DATA" as a DM to @pmunfiltered.in and we'll remove your record within 7 days. You can also remove the app's access from Instagram settings at any time.</p>
<p>Last updated: 2 December 2026.</p></body>`;

async function statusPage(env) {
  const [stats, logs, started] = await Promise.all([env.BOT.get('stats'), env.BOT.get('log'), env.BOT.get('startedAt')]);
  return new Response(JSON.stringify({ startedAt: started, stats: JSON.parse(stats || '{}'), log: JSON.parse(logs || '[]') }, null, 1), { headers: { 'content-type': 'application/json' } });
}

// ---------------------------------------------------------------- entry points
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === '/privacy') return new Response(PRIVACY, { headers: { 'content-type': 'text/html; charset=utf-8' } });
    if (url.pathname === '/playbook' || url.pathname === '/playbook.pdf') {
      // serve the guide as a real PDF that opens straight in the Instagram in-app browser
      const src = 'https://raw.githubusercontent.com/aihub4u/pmunfiltered-assets/main/guides/college-to-pm-playbook.pdf';
      const r = await fetch(src, { cf: { cacheTtl: 3600, cacheEverything: true } });
      if (!r.ok) return Response.redirect(src, 302);
      return new Response(r.body, { headers: {
        'content-type': 'application/pdf',
        'content-disposition': 'inline; filename="College-to-PM-Playbook.pdf"',
        'cache-control': 'public, max-age=3600',
      } });
    }
    if (url.pathname === '/status') {
      if (url.searchParams.get('key') !== env.VERIFY_TOKEN) return new Response('forbidden', { status: 403 });
      return statusPage(env);
    }
    if (url.pathname !== '/webhook') return new Response('PM Unfiltered bot is running', { status: 200 });

    if (req.method === 'GET') {
      const ok = url.searchParams.get('hub.mode') === 'subscribe' && url.searchParams.get('hub.verify_token') === env.VERIFY_TOKEN;
      return ok ? new Response(url.searchParams.get('hub.challenge')) : new Response('bad verify token', { status: 403 });
    }
    if (req.method !== 'POST') return new Response('method not allowed', { status: 405 });

    const body = await req.text();
    const sig = (req.headers.get('x-hub-signature-256') || '').replace('sha256=', '');
    if (!sig || sig !== (await hmacHex(env.IG_APP_SECRET, body))) return new Response('bad signature', { status: 401 });

    const api = makeApi(env);
    const data = JSON.parse(body);
    for (const entry of data.entry || []) {
      for (const ev of entry.messaging || []) {
        try { await handleMessaging(env, api, ev); } catch (e) { await log(env, 'messaging error: ' + e.message); }
      }
      for (const ch of entry.changes || []) {
        // if Meta ever grants comment webhooks, handle them too (deduped with the poller)
        if (ch.field === 'comments' && ch.value?.id && !(await env.BOT.get(`seen:${ch.value.id}`))) {
          await env.BOT.put(`seen:${ch.value.id}`, '1', { expirationTtl: 14 * 86400 });
          if (matchesKeyword(ch.value.text, cfg(env).KEYWORDS)) {
            try { await handleKeywordComment(env, api, { id: ch.value.id, text: ch.value.text, from: ch.value.from }); }
            catch (e) { await log(env, 'comment webhook error: ' + e.message); }
          }
        }
      }
    }
    return new Response('ok');
  },

  async scheduled(event, env, ctx) {
    const api = makeApi(env);
    try { await pollComments(env, api); } catch (e) { await log(env, 'poll error: ' + e.message); }
    // refresh the 60-day token once a week
    const last = Number((await env.BOT.get('tokenRefreshedAt')) || 0);
    if (Date.now() - last > 7 * 864e5) {
      try { await api.refreshToken(); await env.BOT.put('tokenRefreshedAt', String(Date.now())); await log(env, 'token refreshed'); }
      catch (e) { await log(env, 'token refresh error: ' + e.message); }
    }
  },
};

export const _test = { makeApi, hmacHex, MSG, BTN_GET, BTN_FOLLOWED };
