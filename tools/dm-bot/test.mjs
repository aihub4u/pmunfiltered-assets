// Local tests with simulated Instagram data. Run: node test.mjs
import assert from 'node:assert/strict';
import worker, {matchesKeyword, pollComments, handleMessaging, _test} from './worker.js';

const kv = () => { const m = new Map(); return { m, get: async (k) => (m.has(k) ? m.get(k) : null), put: async (k, v) => m.set(k, v), delete: async (k) => m.delete(k) }; };
const env = () => ({ BOT: kv(), IG_TOKEN: 't0', IG_APP_SECRET: 'sec', VERIFY_TOKEN: 'vt', GUIDE_URL: 'https://example.com/guide.pdf', IG_USERNAME: 'pmunfiltered.in' });
const now = Date.now(); const iso = (ms) => new Date(ms).toISOString();

function fakeApi({follows = true, failButton = false} = {}) {
  const calls = [];
  const comments = {
    m1: [
      {id: 'c1', text: 'PM 🙌', timestamp: iso(now - 60e3), from: {id: 'u1', username: 'riya'}},
      {id: 'c2', text: 'I am a PM and this is so true, my manager does this every single day', timestamp: iso(now - 50e3), from: {id: 'u2', username: 'aman'}},
      {id: 'c3', text: 'send playbook pls', timestamp: iso(now - 40e3), from: {id: 'u3', username: 'neha'}},
      {id: 'c4', text: 'PM', timestamp: iso(now - 30e3), from: {id: 'me', username: 'pmunfiltered.in'}},
      {id: 'c5', text: 'pm', timestamp: iso(now - 9 * 864e5), from: {id: 'u5', username: 'old'}},
    ],
  };
  return {
    calls,
    recentMedia: async () => ({data: [{id: 'm1', comments_count: 5}, {id: 'm2', comments_count: 0}]}),
    comments: async (id) => { calls.push(['comments', id]); return {data: comments[id] || []}; },
    replyToComment: async (id, msg) => calls.push(['public', id, msg]),
    privateReply: async (id, msg) => { if (failButton && msg.quick_replies) throw new Error('no buttons'); calls.push(['private', id, msg]); },
    send: async (id, msg) => calls.push(['send', id, msg]),
    profile: async () => ({is_user_follow_business: follows}),
  };
}

// keyword matching
assert.equal(matchesKeyword('PM', 'pm,playbook'), true);
assert.equal(matchesKeyword('pm 🔥🔥', 'pm,playbook'), true);
assert.equal(matchesKeyword('Please send the playbook!', 'pm,playbook'), true);
assert.equal(matchesKeyword('I am a PM and this is so true every day', 'pm,playbook'), false);
assert.equal(matchesKeyword('lol', 'pm,playbook'), false);

// polling: only fresh keyword comments from others, within 7 days, once
{
  const e = env(); await e.BOT.put('startedAt', iso(now - 864e5 * 10));
  const api = fakeApi();
  assert.equal(await pollComments(e, api), 2);                    // c1 + c3
  const priv = api.calls.filter((c) => c[0] === 'private').map((c) => c[1]);
  assert.deepEqual(priv, ['c1', 'c3']);
  assert.equal(api.calls.filter((c) => c[0] === 'public').length, 2);
  assert.ok(api.calls.find((c) => c[0] === 'private').at(2).quick_replies);
  assert.equal(await pollComments(e, api), 0);                    // count unchanged -> skipped
  assert.equal(api.calls.filter((c) => c[0] === 'comments').length, 1);
  await e.BOT.put('mc:m1', '4');                                  // force re-read: nothing re-sent
  assert.equal(await pollComments(e, api), 0);
}
// first run never DMs comments made before the bot went live
{
  const e = env(); const api = fakeApi();
  assert.equal(await pollComments(e, api), 0);
}
// fallback when buttons aren't allowed in a private reply
{
  const e = env(); await e.BOT.put('startedAt', iso(now - 864e5));
  const api = fakeApi({failButton: true});
  await pollComments(e, api);
  assert.ok(api.calls.filter((c) => c[0] === 'private').every((c) => !c[2].quick_replies && /Reply PM/.test(c[2].text)));
}
// DM flow: follower gets the guide, once
{
  const e = env(); const api = fakeApi({follows: true});
  const ev = {sender: {id: 'u1'}, message: {mid: 'x', text: 'Send the playbook', quick_reply: {payload: _test.BTN_GET}}};
  assert.equal(await handleMessaging(e, api, ev), 'sent');
  assert.match(api.calls.at(-1)[2].text, /example\.com\/guide\.pdf/);
  assert.equal(await handleMessaging(e, api, ev), 'resent');
}
// DM flow: non-follower asked to follow, then gets guide after following
{
  const e = env(); const api = fakeApi({follows: false});
  const ev = {sender: {id: 'u9'}, message: {text: 'pm'}};
  assert.equal(await handleMessaging(e, api, ev), 'asked_to_follow');
  assert.match(api.calls.at(-1)[2].text, /followers only/);
  assert.equal(api.calls.at(-1)[2].quick_replies[0].payload, _test.BTN_FOLLOWED);
  assert.equal(await handleMessaging(e, api, {sender: {id: 'u9'}, message: {text: 'I followed ✅', quick_reply: {payload: _test.BTN_FOLLOWED}}}), 'asked_to_follow');
  assert.match(api.calls.at(-1)[2].text, /can't see the follow/);
  const api2 = fakeApi({follows: true});
  assert.equal(await handleMessaging(e, api2, {sender: {id: 'u9'}, message: {text: 'followed', quick_reply: {payload: _test.BTN_FOLLOWED}}}), 'sent');
}
// ignore echoes and unrelated chat; deletion works
{
  const e = env(); const api = fakeApi();
  assert.equal(await handleMessaging(e, api, {sender: {id: 'u1'}, message: {text: 'hi', is_echo: true}}), 'ignored');
  assert.equal(await handleMessaging(e, api, {sender: {id: 'u1'}, message: {text: 'nice reel bro'}}), 'ignored');
  await e.BOT.put('user:u1', '{"sent":"x"}');
  assert.equal(await handleMessaging(e, api, {sender: {id: 'u1'}, message: {text: 'Delete my data'}}), 'deleted');
  assert.equal(await e.BOT.get('user:u1'), null);
}
// webhook endpoint: verification + signature check
{
  const e = env();
  const v = await worker.fetch(new Request('https://x.dev/webhook?hub.mode=subscribe&hub.verify_token=vt&hub.challenge=42'), e);
  assert.equal(await v.text(), '42');
  const bad = await worker.fetch(new Request('https://x.dev/webhook', {method: 'POST', body: '{}', headers: {'x-hub-signature-256': 'sha256=nope'}}), e);
  assert.equal(bad.status, 401);
  const body = JSON.stringify({object: 'instagram', entry: [{messaging: [{sender: {id: 'u1'}, message: {text: 'hello'}}]}]});
  const good = await worker.fetch(new Request('https://x.dev/webhook', {method: 'POST', body, headers: {'x-hub-signature-256': 'sha256=' + await _test.hmacHex('sec', body)}}), e);
  assert.equal(good.status, 200);
  const p = await worker.fetch(new Request('https://x.dev/privacy'), e);
  assert.match(await p.text(), /Privacy policy/);
}
console.log('all tests passed');
