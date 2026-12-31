// 人生五打席: ランキング。
// 順位はメモリ上で計算し、変わった人だけを1分ごとに Upstash Redis へまとめて書く
// (無料枠のコマンド数を使い切らないため)。鍵が設定されていなければ何もしない。
import crypto from 'node:crypto';
import zlib from 'node:zlib';
import TREE from './godaseki-tree.js';
import { checkName, bannedName } from './godaseki-names.js';

const NEW_HOME = 'https://godaseki.2rzr7tbc4z.workers.dev'; // ゲーム本体を置いた Cloudflare の住所。ここからの通信だけ受け付ける

const KEY = 'godaseki:players:2'; // 数字を変えると空のランキングから始まる(前の分は保存先に残る。2 = 2026-12-30 早期引退ルールから)
const CATS = ['h', 'hr', 'bb', 'k']; // 安打・本塁打・四球・三振
const CODES = { o: [], k: ['k'], b: ['bb'], 1: ['h'], 2: ['h'], 3: ['h'], 4: ['h', 'hr'] };
const BA = { h: 1, hr: 1 }; // 打数を添える部門
const PA = 5;            // 1試合は必ず5打席
const MAX_GAMES = 18;    // 12歳から40歳までにこれ以上は打てない
const MAX_PLAYERS = 100000;
// 進路の木と格付け(public/godaseki/index.html から書き出したもの)。結果から次の進路をサーバーでも計算して、到達点のうそを防ぐ
/** 今日の五打席: 1日1回、全員が同じ球を打つ。日本時間0時で切り替わり、初日は2026年12月31日 */
const DAY0 = Date.UTC(2026, 11, 31) / 864e5;
export const dayOf = (ms) => Math.floor((ms + 9 * 3600e3) / 864e5);
const dayKey = (d) => `godaseki:day:${d}`;
const BASES = { 1: 1, 2: 2, 3: 3, 4: 4 };
/** 低迷したら早めに引退: 草野球まわりは一生で合わせて stay 試合まで。一軍より下で同じ場所に居座るのも stay 回まで */
const bump = (vis, id) => { const v = { ...vis, [id]: (vis?.[id] || 0) + 1 }; if (TREE.low.includes(id)) v._low = (v._low || 0) + 1; return v; };
const stuck = (to, vis) => { const n = TREE.nodes[to]; return !n.y && n.lv < 3 && ((vis[to] || 0) >= TREE.stay || (TREE.low.includes(to) && (vis._low || 0) >= TREE.stay)); };
/** 打席の並びと今いる場所から、次の行き先。vis はこれまでに各所で出た試合数(いまの試合は含まない) */
export function nextNode(at, age, log, vis0 = {}) {
  const vis = bump(vis0, at);
  const n = TREE.nodes[at], need = TREE.needs[n.lv];
  const h = log.filter((x) => BASES[x]).length, tb = log.reduce((a, x) => a + (BASES[x] || 0), 0);
  const sc = h + 0.6 * (tb - h) + 0.45 * log.filter((x) => x === 'b').length - 0.1 * log.filter((x) => x === 'k').length + 1e-6;
  let g = 0; while (g < need.length && sc < need[g]) g++;
  const to = n.next[g];
  if (to.startsWith('END_')) return { at: null, over: true, reach: to, vis };
  if (stuck(to, vis)) return { at: null, over: true, reach: null, vis };
  const a = TREE.nodes[to].y || Math.max(18, age) + TREE.step;
  return a >= TREE.retire ? { at: null, over: true, reach: null, vis } : { at: to, age: a, over: false, reach: to, vis };
}
/** 途中から参加した人の経歴が、木の上でつながっているか。つながっていれば今の場所と年齢と最高到達点 */
function walk(ids) {
  let age = 12, top = null, vis = {};
  for (let i = 0; i < ids.length; i++) {
    const n = TREE.nodes[ids[i]];
    if (!n || (i ? !(TREE.nodes[ids[i - 1]].next.includes(ids[i]) || TREE.old[ids[i - 1]]?.includes(ids[i])) : ids[i] !== 'kid')) return null;
    if (i) age = n.y || Math.max(18, age) + TREE.step;
    age = Math.min(age, TREE.retire - TREE.step - 1); // 2年刻みだった版から続いている人生は、年齢だけ合わせる
    top = higher(top, ids[i]);
    if (i < ids.length - 1) vis = bump(vis, ids[i]);
  }
  return { at: ids[ids.length - 1], age, top, vis };
}
/** 1試合目から全部の打席の並びをたどり直す。進路が結果と合わない・途中で終わっているはずなら null */
function replay(ids, logs) {
  let at = 'kid', age = 12, vis = {}, top = null, over = false;
  const sum = zero(); let tb = 0;
  for (let i = 0; i < logs.length; i++) {
    const was = ids[i];
    if (over || (was !== at && !(i && TREE.old[ids[i - 1]]?.includes(was)))) return null;
    top = higher(top, was);
    const nx = nextNode(was, age, logs[i], vis);
    for (const x of logs[i]) { tb += BASES[x] || 0; for (const k of CODES[x]) sum[k]++; }
    at = nx.at; age = nx.age ?? age; vis = nx.vis; over = nx.over; top = higher(top, nx.reach);
  }
  return { ...sum, tb, n: logs.length, at, age, vis, over, top };
}
const higher = (a, b) => (b && TREE.tops[b] && (!a || TREE.tops[b][0] > TREE.tops[a][0]) ? b : a);
/** 到達点に添える成績。1試合は必ず5打席なので、打数=打席-四球 */
const statOf = (c) => ({ h: c.h, ab: c.n * PA - c.bb, hr: c.hr, bb: c.bb, ...(c.tb === undefined ? {} : { tb: c.tb }) });
/** 出塁率+長打率(1000倍)。塁打数を残していない前の記録は出せない */
const opsOf = (t) => (t.tb === undefined || !(t.ab > 0) ? undefined : Math.round(((t.h + t.bb) / (t.ab + t.bb) + t.tb / t.ab) * 1000));
/** 記録を出した人生の打席。左だけ印をつけ、印のない記録(左打ちができる前のものも)は右 */
const sideOf = (c) => (c.s === 'L' ? { s: 'L' } : {});
const sideName = (c) => (c?.s === 'L' ? '左' : '右');
/** 成績を持たない前の版の記録を、いまの人生が同じものなら補う */
function fillTop(p) {
  const l = p.life;
  if (l && l.n === undefined) l.n = l.g;
  if (p.top && !p.top.l && l && l.top === p.top.id && l.h === p.top.h) Object.assign(p.top, statOf(l), { l: l.id });
  if (p.top) p.top.v = topVal(p.top);
  // 最多安打・最多本塁打を出した人生の打数
  if (!p.ba) {
    p.ba = {};
    for (const k of ['h', 'hr']) {
      if (l && l[k] === p.best[k]) p.ba[k] = { l: l.id, ab: statOf(l).ab };
      else if (p.top && p.top.ab !== undefined && p.top[k] === p.best[k]) p.ba[k] = { l: '', ab: p.top.ab };
    }
  }
  return p;
}
/** ベストナインの順位: 到達点 → 打率 → 安打数(安打数の部門と同じ顔ぶれにならないよう、打率を先に見る) */
const NINE = 9;
const SWAP = 5 * 60e3; // 起動からこの間は、入れ替わる前のサーバーがまだ書いているかもしれない
/** 同じ人の記録が2つに分かれたとき(サーバーの入れ替え中など)、どちらの良い記録も失わないように合わせる */
const gamesOf = (t) => ((t.ab || 0) + (t.bb || 0)) / PA;
export function merge(a, b) {
  if (!a || !b) return a || b;
  const [x, y] = a.t >= b.t ? [a, b] : [b, a]; // x = 新しいほう
  const p = { ...x, best: { ...x.best }, ba: { ...x.ba }, ...(x.pf || y.pf ? { pf: x.pf || y.pf } : {}) };
  if (x.aw || y.aw) { p.aw = { ...x.aw }; for (const k in y.aw || {}) p.aw[k] = Math.min(p.aw[k] || 9, y.aw[k]); }
  if (x.hi || y.hi) { p.hi = { ...x.hi }; for (const k in y.hi || {}) p.hi[k] = Math.min(p.hi[k] || Infinity, y.hi[k]); }
  if (x.hy || y.hy) { p.hy = { ...x.hy }; for (const n in y.hy || {}) { p.hy[n] = { ...p.hy[n] }; for (const k in y.hy[n]) p.hy[n][k] = Math.min(p.hy[n][k] || Infinity, y.hy[n][k]); } }
  for (const k of CATS) if ((y.best?.[k] || 0) > (p.best[k] || 0)) { p.best[k] = y.best[k]; if (y.ba?.[k]) p.ba[k] = y.ba[k]; }
  if (x.life && y.life && x.life.id === y.life.id && (y.life.n || 0) > (x.life.n || 0)) p.life = y.life;
  if (y.top && (!x.top || (x.top.l && x.top.l === y.top.l ? gamesOf(y.top) > gamesOf(x.top) : y.top.v > x.top.v))) p.top = y.top;
  return p;
}
const avgOf = (s) => (s.ab > 0 ? Math.round((s.h / s.ab) * 1000) : 0);
const topVal = (s) => TREE.tops[s.id][0] * 1e7 + avgOf(s) * 1000 + Math.min(999, s.h);
const zero = () => ({ h: 0, hr: 0, bb: 0, k: 0 });
/** 人の手では出せない成績か。いまの数字で毎回見るので、打率が落ち着けば自動で戻る。データは消さない */
const over = (ab, h, hr) => ab >= 25 && (h / ab >= 0.8 || hr / ab >= 0.55);
export const odd = (p) => {
  const l = p.life, b = p.best || {}, ba = p.ba || {};
  return Boolean((p.top && over(p.top.ab || 0, p.top.h || 0, p.top.hr || 0)) || (l && over(l.n * PA - l.bb, l.h, l.hr)) || over(ba.h?.ab || 0, b.h || 0, 0) || over(ba.hr?.ab || 0, 0, b.hr || 0));
};
/** 日本時間の月曜0時で切り替わる週番号 */
export const weekOf = (ms) => Math.floor((Math.floor((ms + 9 * 3600e3) / 86400e3) + 3) / 7);

/** 貼り間違いを直す: 引用符・空白・「名前=」ごとの貼り付け・https抜け・redis:// 形式・URLとトークンの入れ違い */
export function fixKeys(url = '', token = '') {
  const clean = (x) => String(x).trim().replace(/^(export\s+)?UPSTASH_REDIS_REST_(URL|TOKEN)\s*=\s*/i, '').replace(/^["'`“”\s]+|["'`“”\s]+$/g, '');
  let u = clean(url), t = clean(token);
  if (/upstash\.io/i.test(t) && !/upstash\.io/i.test(u)) [u, t] = [t, u];
  const m = u.match(/rediss?:\/\/[^:\s]*:([^@\s]+)@([^:/\s]+)/i);
  if (m) { u = m[2]; t = t && !/:\/\//.test(t) ? t : m[1]; }
  if (u && !/^https?:\/\//i.test(u)) u = 'https://' + u;
  if (/upstash\.io/i.test(u)) u = u.replace(/:\d+(?=\/|$)/, '').replace(/\/+$/, '');
  return { url: u, token: t };
}
/** 鍵の中身は出さずに、どこを直せばいいかだけ伝える */
function whyOf(e) {
  const m = String(e.message);
  if (/NOPERM|read.?only/i.test(m)) return 'トークンが読み取り専用です。Read-Onlyではない方を入れてください';
  if (/WRONGPASS|unauthorized|HTTP 40[13]/i.test(m)) return 'トークンが違います(UPSTASH_REDIS_REST_TOKEN)';
  if (/parse URL|Invalid URL|ENOTFOUND|fetch failed|HTTP 404/i.test(m + ' ' + (e.cause && e.cause.code))) return 'URLが違います(UPSTASH_REDIS_REST_URL)';
  if (/max requests limit|limit exceeded/i.test(m)) return '無料枠の上限に達しました';
  return '保存先につながりません';
}

const glLog = { h: 0, n: 0 };
export function createRank({ url, token, hide = '', now = Date.now, flushMs = 60000, minGap = 28000, log = console.log, manual = false } = {}) {
  ({ url, token } = fixKeys(url, token));
  const on = Boolean(url && token);
  const players = new Map(); // id -> {n,w,wk,best,life,t}
  const dirty = new Set();
  const hidden = new Set(hide.split(',').map((s) => s.trim()).filter(Boolean));
  const hits = new Map();
  const days = new Map(); // 日 -> Map(id -> 記録)。今日と昨日だけ持つ
  const dayDirty = new Map(); // 'id' ごとの書き込み待ち: 日 -> Set(id)
  const kept = new Set(); // 消える期限を付けた日
  const born = now();
  let ready = false, lastErr = '', boards = new Map(), flushing = null;

  async function redis(cmd) {
    const r = await fetch(url, { method: 'POST', headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd), signal: AbortSignal.timeout(15000) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || j.error) throw new Error(j.error || `HTTP ${r.status}`);
    return j.result;
  }
  async function load() {
    let cur = '0', n = 0;
    do {
      const [next, flat] = await redis(['HSCAN', KEY, cur, 'COUNT', '1000']);
      for (let i = 0; i < flat.length; i += 2) {
        try {
          const p = fillTop(JSON.parse(flat[i + 1])), m = players.get(flat[i]);
          if (!m) { players.set(flat[i], p); n++; } else if (m.t !== p.t) { players.set(flat[i], merge(m, p)); dirty.add(flat[i]); n++; }
        } catch { /* 壊れた1件は飛ばす */ }
      }
      cur = String(next);
    } while (cur !== '0');
    boards.clear();
    for (const d of [dayOf(now()) - 1, dayOf(now())]) await loadDay(d);
    return n;
  }
  const dayMap = (d) => { if (!days.has(d)) days.set(d, new Map()); return days.get(d); };
  async function loadDay(d) {
    const m = dayMap(d), flat = (await redis(['HGETALL', dayKey(d)])) || [];
    for (let i = 0; i < flat.length; i += 2) if (!m.has(flat[i])) try { m.set(flat[i], JSON.parse(flat[i + 1])); } catch { /* 壊れた1件は飛ばす */ }
    boards.delete('day' + d);
  }
  async function flushDays() {
    for (const [d, set] of dayDirty) {
      if (!set.size) { if (d < dayOf(now()) - 1) { dayDirty.delete(d); days.delete(d); boards.delete('day' + d); } continue; }
      const ids = [...set].slice(0, 2000);
      ids.forEach((i) => set.delete(i));
      try {
        await redis(['HSET', dayKey(d), ...ids.flatMap((i) => [i, JSON.stringify(dayMap(d).get(i))])]);
        if (!kept.has(d)) { await redis(['EXPIRE', dayKey(d), String(40 * 86400)]); kept.add(d); }
      } catch (e) { ids.forEach((i) => set.add(i)); lastErr = whyOf(e); log('今日の五打席: 保存に失敗', e.message); }
    }
  }
  async function flush() {
    if (!on || !ready || !dirty.size) return;
    if (flushing) return flushing;
    const ids = [...dirty].slice(0, 2000);
    ids.forEach((i) => dirty.delete(i));
    flushing = (async () => {
      if (now() - born < SWAP) { // 上書きで消さないように、いま保存されている分と合わせてから書く
        const cur = await redis(['HMGET', KEY, ...ids]);
        ids.forEach((id, k) => { if (cur?.[k]) try { players.set(id, merge(players.get(id), fillTop(JSON.parse(cur[k])))); } catch { /* 壊れた1件は飛ばす */ } });
        boards.clear();
      }
      return redis(['HSET', KEY, ...ids.flatMap((i) => [i, JSON.stringify(players.get(i))])]);
    })()
      .then(() => { lastErr = ''; }, (e) => { ids.forEach((i) => dirty.add(i)); lastErr = whyOf(e); log('人生五打席ランキング: 保存に失敗', e.message); })
      .finally(() => { flushing = null; });
    return flushing;
  }
  async function start() {
    if (!on) return;
    for (let wait = 5000; !ready; wait = Math.min(wait * 2, 120000)) {
      try { const n = await load(); ready = true; lastErr = ''; log(`人生五打席ランキング: ${n}人を読み込み`); } catch (e) {
        lastErr = whyOf(e); log('人生五打席ランキング: 読み込みに失敗', e.message);
        await new Promise((z) => { const t = setTimeout(z, wait); t?.unref?.(); });
      }
    }
    if (manual) return; // 書き込みと読み直しの時間は、呼ぶ側(Cloudflare)が決める
    // 入れ替わりで止まる前のサーバーが最後に書いた分を拾い直す
    for (const ms of [90000, 240000]) setTimeout(() => load().catch(() => {}), ms).unref();
    setInterval(() => { stamp(); watch(); flush(); flushDays(); }, flushMs).unref();
  }

  const idOf = (secret) => crypto.createHash('sha256').update('godaseki:' + secret).digest('base64url').slice(0, 16);
  const okSecret = (s) => typeof s === 'string' && /^[A-Za-z0-9_-]{20,64}$/.test(s);
  function wk(p) { const w = weekOf(now()); if (p.w !== w) { p.w = w; p.wk = zero(); } return p.wk; }
  function touch(id, p) { p.t = now(); players.set(id, p); dirty.add(id); }
  /** 入れ替わった直後に来た知らない人は、保存先にいないか確かめてから受け付ける */
  async function adopt(pid) {
    if (!okSecret(pid) || now() - born > SWAP) return;
    const id = idOf(pid);
    if (players.has(id)) return;
    try { const v = await redis(['HGET', KEY, id]); if (v && !players.has(id)) { players.set(id, fillTop(JSON.parse(v))); boards.clear(); } } catch { /* 読めなければ新しい人として扱い、書くときに合わせる */ }
  }
  const fail = (code, why, extra) => ({ code, body: { ok: false, why, ...extra } });

  function setName({ pid, name }) {
    if (!okSecret(pid)) return fail(400, '記録IDが正しくありません');
    const c = checkName(name);
    if (!c.ok) return fail(400, c.why);
    const id = idOf(pid);
    let p = players.get(id);
    if (!p) { if (players.size >= MAX_PLAYERS) return fail(503, '満員です'); p = { n: '', w: weekOf(now()), wk: zero(), best: zero(), life: null, t: 0, g: 0, c: now() }; }
    p.n = c.name; touch(id, p); moved(id);
    return { code: 200, body: { ok: true, name: c.name, id } };
  }
  /** 人生の始まりの時刻を押した札。後でまとめて送られても、その間に本当に遊べたかを確かめられる(サーバーには残さない) */
  const tkKey = crypto.createHash('sha256').update('godaseki-start:' + token).digest();
  const tkSig = (life, t) => crypto.createHmac('sha256', tkKey).update(`${life}:${t}`).digest('base64url').slice(0, 20);
  const okLife = (x) => typeof x === 'string' && /^[A-Za-z0-9_-]{6,24}$/.test(x);
  function startLife({ life }) {
    if (!okLife(life)) return fail(400, '試合の記録が正しくありません');
    const t = Math.floor(now() / 1000).toString(36);
    return { code: 200, body: { ok: true, tk: `${t}.${tkSig(life, t)}` } };
  }
  function startedAt(life, tk) {
    const m = typeof tk === 'string' && /^([0-9a-z]{4,9})\.([A-Za-z0-9_-]{20})$/.exec(tk);
    return m && m[2] === tkSig(life, m[1]) ? parseInt(m[1], 36) * 1000 : 0;
  }
  /** 端末ごとに一度だけ渡す札。名前を決める前から遊んでいたことを、後で確かめるために使う */
  function deviceTicket({ pid }) {
    if (!okSecret(pid)) return fail(400, '記録IDが正しくありません');
    const t = Math.floor(now() / 1000).toString(36);
    return { code: 200, body: { ok: true, tk: `${t}.${tkSig('p:' + idOf(pid), t)}` } };
  }
  /** n試合を遊ぶのに最低でもかかる時間。毎打席の初球を機械で打ち続けても1試合32秒、ふつうは43秒以上(2026-12-31に実測) */
  const needMs = (n) => (n < 5 ? n * 28 : n * 36) * minGap / 28;
  /** 1試合(5打席)の結果を受け取る。合計は送らせず、打席の並びからサーバーが数える */
  function addGame({ pid, life, seq, log: L, path, bat, logs, tk }) {
    if (!okSecret(pid)) return fail(400, '記録IDが正しくありません');
    const id = idOf(pid), p = players.get(id);
    if (!p) return fail(409, '先に名前を決めてください');
    if (!Array.isArray(L) || L.length !== PA || !L.every((x) => typeof x === 'string' && Object.hasOwn(CODES, x))) return fail(400, '打席の記録が正しくありません');
    if (typeof life !== 'string' || !/^[A-Za-z0-9_-]{6,24}$/.test(life) || !Number.isInteger(seq) || seq < 1 || seq > MAX_GAMES) return fail(400, '試合の記録が正しくありません');
    const same = p.life && p.life.id === life;
    // 1試合目からの全打席が付いていれば、たどり直した数字をそのまま使う(途中が抜けていても元に戻る)
    let full = null;
    if (Array.isArray(logs) && logs.length === seq && Array.isArray(path) && path.length === seq && path.every((x) => typeof x === 'string' && Object.hasOwn(TREE.nodes, x))) {
      const all = logs.map((x) => (typeof x === 'string' ? [...x] : []));
      if (all.every((x) => x.length === PA && x.every((c) => Object.hasOwn(CODES, c))) && all[seq - 1].join() === L.join()) full = replay(path, all);
    }
    const fix = same && full && seq === p.life.g && (p.life.n ?? p.life.g) < seq; // 抜けていた分の送り直し
    // 塁打数を残していなかった頃の人生は、送り直しの全打席から塁打だけ補う(数字が全部合うときだけ)
    if (same && full && seq === p.life.g && p.life.tb === undefined && p.life.n === seq && CATS.every((k) => p.life[k] === full[k])) {
      p.life.tb = full.tb;
      if (p.top && p.top.l === life && p.top.h === full.h && p.top.ab === statOf(p.life).ab) p.top.tb = full.tb;
      touch(id, p); moved(id);
    }
    if (same && seq <= p.life.g && !fix) return { code: 200, body: { ok: true, dup: true, me: mine(id) } }; // 送り直し
    // 前の記録(初めてなら登録)からの時間か、人生の始まりの札からの時間のどちらかで、その試合数を遊べたことが分かればよい。足りなければ、時間がたつまで待ってもらう
    const add0 = Math.max(1, seq - (same ? p.life.g : 0)), wait = needMs(add0) - (now() - (p.g || p.c || 0)), t0 = startedAt(life, tk), first = !p.g && full;
    // 初めて登録する人の最初の1人生だけは、時間を見ない(確かめるための接続が全体の6割を占めていたため)。全打席の並びと進路のつじつまは確かめる
    if (wait > 0 && !first && !(t0 && now() - t0 >= needMs(seq) && now() - (p.g || 0) >= minGap)) return fail(429, '試合が早すぎます', { retry: Math.max(minGap, wait) });
    if (same && p.life.over && !fix) return fail(400, 'この人生はもう終わっています');
    const c = same ? p.life : { id: life, g: 0, n: 0, ...zero(), prev: p.top || null, ...(bat === 'L' ? { s: 'L' } : {}) }; // 打席は人生の最初に決まる // 途中から参加した人生は、そこから数える
    const add = zero();
    for (const x of L) for (const k of CODES[x]) add[k]++;
    const w = wk(p);
    c.n = full ? full.n : (c.n ?? c.g) + 1; // この人生で数えた試合数
    const tb = L.reduce((a, x) => a + (BASES[x] || 0), 0);
    if (full) c.tb = full.tb; else if (!same) { if (seq === 1) c.tb = tb; } else if (c.tb !== undefined) c.tb += tb;
    p.ba ??= {};
    for (const k of CATS) { const v = full ? full[k] : c[k] + add[k]; w[k] += Math.max(0, v - c[k]); c[k] = v; }
    for (const k of CATS) {
      // 記録を出した人生が続く間は、打てなかった試合の打数も足していく
      if (k in BA && (c[k] > p.best[k] || p.ba[k]?.l === life)) p.ba[k] = { l: life, ab: statOf(c).ab, ...sideOf(c) };
      p.best[k] = Math.max(p.best[k], c[k]);
    }
    // 到達点: 続きの試合はサーバーが計算した場所を使い、途中参加のときだけ送られた経歴を確かめて使う
    if (full) { c.at = full.at; c.age = full.age; c.vis = full.vis; c.over = full.over; c.top = full.top; }
    let pos = full ? null : seq === 1 ? { at: 'kid', age: 12, top: 'kid', vis: {} } : same && c.at && c.vis && seq === c.g + 1 ? c : null;
    if (!full && !pos && Array.isArray(path) && path.length === seq && path.every((x) => typeof x === 'string')) pos = walk(path);
    if (pos) {
      const nx = nextNode(pos.at, pos.age, L, pos.vis);
      c.top = higher(higher(c.top || null, pos.top), nx.reach); c.at = nx.at; c.age = nx.age; c.over = nx.over; c.vis = nx.vis;
    } else if (!full) c.at = null;
    // 続いている人生の打率は上下するので、前の人生までの最高(prev)と毎回比べ直す
    if (c.prev === undefined) c.prev = p.top && p.top.l !== life ? p.top : null;
    // ベストナインは、1試合目から全部数えた人生だけ(抜けがあると打率が正しくない)
    if (c.top && c.n === seq) { const t = { id: c.top, l: life, ...statOf(c), ...sideOf(c), d: now() }; t.v = topVal(t); p.top = c.prev && c.prev.v >= t.v ? c.prev : t; }
    c.g = seq; p.life = c; p.g = now();
    touch(id, p); moved(id);
    return { code: 200, body: { ok: true, add, me: mine(id) } };
  }
  /** 今日の五打席。log があれば記録(最初の1回だけ)、なければ順位を見るだけ */
  function daily({ pid, day, log: L, far, bat, lite }) {
    const t = dayOf(now()), id = okSecret(pid) ? idOf(pid) : null;
    if (!Number.isInteger(day) || day < DAY0) return fail(400, 'まだ始まっていません');
    if (L !== undefined) {
      if (!id) return fail(400, '記録IDが正しくありません');
      // 0時をまたいで打ち終えた人のために、前の日の分も1時間だけ受け付ける
      if (day !== t && !(day === t - 1 && dayOf(now() - 3600e3) === day)) return fail(400, 'この日の受付は終わりました');
      if (!Array.isArray(L) || L.length !== PA || !L.every((x) => typeof x === 'string' && Object.hasOwn(CODES, x))) return fail(400, '打席の記録が正しくありません');
      if (!players.has(id)) return fail(409, '先に名前を決めてください');
      const m = dayMap(day);
      if (!m.has(id)) {
        if (m.size >= MAX_PLAYERS) return fail(503, '満員です');
        const n = (c) => L.filter((x) => x === c).length, h = L.filter((x) => BASES[x]).length;
        const v = L.reduce((a, x) => a + (BASES[x] || 0), 0) + n('b'), top = n('4') ? 175 : 135;
        const f = h && Number.isInteger(far) ? Math.max(0, Math.min(top, far)) : 0;
        m.set(id, { v, h, hr: n('4'), bb: n('b'), ab: PA - n('b'), far: f, l: L.join(''), t: now(), ...(bat === 'L' ? { s: 'L' } : {}) });
        if (!dayDirty.has(day)) dayDirty.set(day, new Set());
        dayDirty.get(day).add(id); boards.delete('day' + day);
      }
    } else if (day !== t && day !== t - 1) return fail(400, 'この日の順位はもう見られません');
    const rows = dayBoard(day), i = id ? rows.findIndex((r) => r.id === id) : -1;
    const pub = (r) => ({ rank: r.rank, name: players.get(r.id)?.n || '', bat: r.s === 'L' ? '左' : '右', v: r.v, h: r.h, ab: r.ab, hr: r.hr, bb: r.bb, far: r.far });
    const y = day > DAY0 ? dayBoard(day - 1)[0] : null;
    return { code: 200, body: { ok: true, list: lite ? [] : rows.slice(0, 50).map((r) => ({ ...pub(r), k: r.id.slice(0, 8), me: r.id === id })), me: i < 0 ? null : { ...pub(rows[i]), of: rows.length }, ...(id && bannedName(players.get(id)?.n) ? { rename: true } : {}), prev: y ? pub(y) : null } };
  }
  /** 塁の合計 → 最長の飛距離。両方同じなら同じ順位 */
  function dayBoard(d) {
    const key = 'day' + d, c = boards.get(key);
    if (c && now() - c.t < 5000) return c.rows;
    const rows = [...(days.get(d) || [])].filter(([id]) => players.get(id)?.n && !hidden.has(id) && !odd(players.get(id)) && !bannedName(players.get(id).n)).map(([id, r]) => ({ id, ...r }));
    rows.sort((a, b) => b.v - a.v || b.far - a.far || a.t - b.t);
    rows.forEach((r, i) => { const p = rows[i - 1]; r.rank = p && p.v === r.v && p.far === r.far ? p.rank : i + 1; });
    boards.set(key, { t: now(), rows });
    return rows;
  }
  /** 1人分の行。順位に載らない人は null */
  function rowOf(span, cat, id, p, w) {
    if (!p.n || hidden.has(id) || odd(p) || bannedName(p.n)) return null;
    if (cat === 'top') return p.top ? [id, p.n, p.top.v, p.t, { top: TREE.tops[p.top.id][1], avg: avgOf(p.top), bat: sideName(p.top), h: p.top.h, ab: p.top.ab, hr: p.top.hr, bb: p.top.bb, ops: opsOf(p.top) }, p.top.d || p.t] : null;
    const v = span === 'week' ? (p.w === w ? p.wk[cat] : 0) : p.best[cat];
    return v > 0 ? [id, p.n, v, p.t, { bat: sideName(p.ba?.[cat]), ...(span === 'life' && p.ba?.[cat] ? { ab: p.ba[cat].ab } : {}) }] : null;
  }
  // ベストナインは同率を作らない: 到達点・打率・安打が同じなら 本塁打 → 先に出した人
  const byTop = (a, b) => b[2] - a[2] || b[4].hr - a[4].hr || a[5] - b[5], byNum = (a, b) => b[2] - a[2] || a[3] - b[3];
  function board(span, cat) {
    const key = span + cat, w = weekOf(now()), c = boards.get(key);
    if (c && c.w === w && now() - c.t < 30000) return c.rows;
    const rows = [];
    for (const [id, p] of players) { const r = rowOf(span, cat, id, p, w); if (r) rows.push(r); }
    rows.sort(cat === 'top' ? byTop : byNum);
    boards.set(key, { w, t: now(), rows, span, cat });
    return rows;
  }
  /** 1人の記録が変わったとき、全員分を並べ直さず、その人の行だけ差し替える */
  function moved(id) {
    const p = players.get(id);
    for (const [key, c] of boards) {
      if (!c.cat) { boards.delete(key); continue; } // 今日の五打席は名前や対象者が変わりうるので作り直す
      const i = c.rows.findIndex((r) => r[0] === id); if (i >= 0) c.rows.splice(i, 1);
      const r = rowOf(c.span, c.cat, id, p, c.w); if (!r) continue;
      const f = c.cat === 'top' ? byTop : byNum; let lo = 0, hi = c.rows.length;
      while (lo < hi) { const m = (lo + hi) >> 1; if (f(c.rows[m], r) <= 0) lo = m + 1; else hi = m; }
      c.rows.splice(lo, 0, r);
    }
  }
  /** 不自然な成績で順位から外れた人・戻った人を、サーバーのログにだけ書く(運営者の確認用。画面にもAPIにも出さない) */
  const out = new Set();
  function watch() {
    if (!ready) return;
    const f = (h, ab, hr) => `${ab}打数${h}安打${hr === undefined ? '' : ` ${hr}本`} ${ab > 0 ? (h / ab).toFixed(3) : '-'}`;
    for (const [id, p] of players) {
      const o = odd(p);
      if (o === out.has(id)) continue;
      if (!o) { out.delete(id); log(`[順位外→復帰] ${p.n} (${id.slice(0, 6)})`); continue; }
      out.add(id);
      const why = [], t = p.top, l = p.life, b = p.best || {}, ba = p.ba || {};
      if (t) why.push(`${over(t.ab || 0, t.h || 0, t.hr || 0) ? '★' : ''}最高到達(${TREE.tops[t.id][1]}) ${f(t.h || 0, t.ab || 0, t.hr || 0)}`);
      if (l) { const ab = l.n * PA - l.bb; why.push(`${over(ab, l.h, l.hr) ? '★' : ''}いまの人生 ${f(l.h, ab, l.hr)}`); }
      if (ba.h) why.push(`${over(ba.h.ab || 0, b.h || 0, 0) ? '★' : ''}最多安打 ${f(b.h || 0, ba.h.ab || 0)}`);
      if (ba.hr) why.push(`${over(ba.hr.ab || 0, 0, b.hr || 0) ? '★' : ''}最多本塁打 ${ba.hr.ab || 0}打数${b.hr || 0}本`);
      log(`[順位外] ${p.n} (${id.slice(0, 6)}) ${why.join(' / ')}`);
    }
    const nm = new Map(); for (const [id, p] of players) if (p.top && TREE.tops[p.top.id][0] >= 17) nm.set(id, p); // 世界一・殿堂入りの人は、載っているかどうかも添える
    const line = [...nm].map(([id, p]) => `${p.n}(${id.slice(0, 6)}) ${TREE.tops[p.top.id][1]} ${f(p.top.h, p.top.ab, p.top.hr)}${odd(p) ? ' 順位外' : hidden.has(id) ? ' 非表示' : bannedName(p.n) ? ' 名前で除外' : ''}`).join(' | ');
    if (line !== watch.last) { watch.last = line; log(`[世界一・殿堂入り ${nm.size}人] ${line}`); }
  }
  /** これまでの最高順位を本人の記録に残す(見ていない間に抜かれても、次に開いたとき称号が届くように)。100位まで */
  function stamp() {
    if (!ready) return;
    award(); close();
    if (!shut()) { wasOpen = true; ranks(); } // 締め切り後は、最高順位も年間の称号も動かさない
  }
  /** 0時を過ぎて最初の用事が来たとき、新しい記録を受け取る前に一度だけ、2026年の最後の順位を称号に残して控える */
  let wasOpen = false, fin = null;
  function close() {
    if (!ready || fin || !wasOpen || !shut()) return;
    boards.clear(); ranks(); fin = final(); log(`[2026年 締め切り] ${fin.top.slice(0, NINE).map((r) => r[1]).join(' / ')} | 安打 ${fin.h[0]?.[1]} ${fin.h[0]?.[2]} | 本塁打 ${fin.hr[0]?.[1]} ${fin.hr[0]?.[2]}`);
  }
  function ranks() {
    const yr = 26;
    for (const [id, p] of players) if (p.hi && !p.hy) { p.hy = { 26: { ...p.hi } }; dirty.add(id); }
    for (const cat of ['top', 'h', 'hr']) {
      let rank = 0;
      board('life', cat).slice(0, 100).forEach((r, i, a) => {
        if (!i || cat === 'top' || a[i - 1][2] !== r[2]) rank = i + 1;
        const p = players.get(r[0]);
        if (p && !(p.hi?.[cat] <= rank)) { p.hi = { ...p.hi, [cat]: rank }; dirty.add(r[0]); }
        if (p && !(p.hy?.[yr]?.[cat] <= rank)) // '27からは決め方が決まるまで残さない
          { p.hy = { ...p.hy, [yr]: { ...p.hy?.[yr], [cat]: rank } }; dirty.add(r[0]); }
      });
    }
  }
  /** 限定称号の日: [上の印, 下の印, 上は何位まで, 下は何位まで]。印の名前は称号の画面と合わせる */
  const PRIZE = new Map([[DAY0, ['hb', 'hb', 1, 9]], [DAY0 + 1, ['f1', 'mg', 5, 50]], [DAY0 + 2, ['f2', 'mg', 5, 50]], [DAY0 + 3, ['f3', 'mg', 5, 50]]]);
  /** その日の順位が決まったら、決めた順位まで(同率を含む)の人に印を残す。一度渡したら取り上げない。同じ印は1人1つ。
      0時をまたいで打ち終えた人の分は1時まで届くので、少し後まで見直す */
  const awDone = new Set();
  function award() {
    if (!ready) return;
    for (const [day, [first, sub, up, low]] of PRIZE) {
      const t = now() + 9 * 3600e3 - (day + 1) * 864e5;
      if (t < 0 || awDone.has(day) || !days.get(day)?.size) continue;
      for (const r of dayBoard(day)) {
        if (r.rank > low) break;
        const p = players.get(r.id), k = r.rank <= up ? first : sub;
        if (!(p.aw?.[k] <= r.rank)) { if (!p.aw?.[k]) log(`[限定称号 ${day - DAY0 + 1}日目] ${r.rank}位 ${p.n} ${r.v}塁 ${r.far}m`); p.aw = { ...p.aw, [k]: r.rank }; dirty.add(r.id); }
      }
      if (t > 70 * 60e3) awDone.add(day);
    }
  }
  /** 2026年の順位は12/31で締め切り。次のシーズンを始めるまで、順位は誰にも出さない(記録は受け取り続ける) */
  const shut = () => dayOf(now()) > DAY0;
  /** 締め切った瞬間の順位表。各部門100位まで */
  const final = () => Object.fromEntries(['top', 'h', 'hr'].map((c) => [c, board('life', c).slice(0, 100)]));
  /** 2026年の表彰: 安打王・本塁打王(同数は全員)とベストナイン。締め切った時点の順位表から出す */
  function awards({ pid }) {
    if (!shut()) return fail(403, 'まだ締め切り前です');
    fin ??= final();
    const id = okSecret(pid) ? idOf(pid) : null, ok = (r) => players.has(r[0]) && !hidden.has(r[0]) && !bannedName(players.get(r[0]).n);
    const pub = (r) => ({ k: r[0].slice(0, 8), name: players.get(r[0]).n, bat: r[4].bat, v: r[2], ab: r[4].ab, h: r[4].h, hr: r[4].hr, ops: r[4].ops, top: r[4].top, ...(r[0] === id ? { me: true } : {}) });
    const king = (c) => { const a = fin[c].filter(ok); return a.filter((r) => r[2] === a[0][2]).slice(0, 5).map(pub); };
    return { code: 200, body: { ok: true, h: king('h'), hr: king('hr'), nine: fin.top.filter(ok).slice(0, NINE).map(pub) } };
  }
  /** 同じ数は同じ順位。next = 一つ上の順位まであと何本か */
  function place(rows, i, solo) {
    const v = rows[i][2], rank = solo ? i + 1 : rows.findIndex((r) => r[2] === v) + 1;
    return { rank, v, of: rows.length, ...rows[i][4], ...(rank > 1 ? { nextTop: rows[rank - 2][4]?.top, nextAvg: rows[rank - 2][4]?.avg, next: rows[rank - 2][2] - v, nextRank: solo ? rank - 1 : rows.findIndex((r) => r[2] === rows[rank - 2][2]) + 1 } : {}) };
  }
  function mine(id) {
    const o = {};
    if (shut()) o.life = {}; else {
    for (const s of ['life']) { o[s] = {}; for (const c of ['h', 'hr']) { // 画面で使う分だけ(「今週」は休止中)
      const r = board(s, c), i = r.findIndex((x) => x[0] === id); o[s][c] = i < 0 ? null : place(r, i); } }
    { const r = board('life', 'top'), i = r.findIndex((x) => x[0] === id); o.life.top = i < 0 ? null : place(r, i, true); } // プロフィールの最高順位に使う
    }
    if (players.get(id)?.hy) o.hy = players.get(id).hy;
    if (players.has(id)) o.my = bestOf(players.get(id));
    const l = players.get(id)?.life; // いま遊んでいる人生の数(自己最多と比べる用)
    if (l) o.now = Object.fromEntries(['h', 'hr'].map((c) => [c, l[c]]));
    return o;
  }
  /** 選手ポスターの設定(称号・背番号・服・見た目)を預かる。決めた形のものだけ残し、行ったことのない段のものは外す */
  function setPoster({ pid, pf }) {
    if (!okSecret(pid)) return fail(400, '記録IDが正しくありません');
    const id = idOf(pid), p = players.get(id);
    if (!p) return fail(409, '先に名前を決めてください');
    if (!pf || typeof pf !== 'object') return fail(400, 'ポスターの設定が正しくありません');
    const lv = p.top ? TREE.tops[p.top.id][0] : 0, need = (k, m) => (Object.hasOwn(m, k) ? lv >= m[k] : true);
    const own = { hb1: p.aw?.hb === 1, hb9: p.aw?.hb > 1, f1: p.aw?.f1, f2: p.aw?.f2, f3: p.aw?.f3, mg: p.aw?.mg };
    if (Object.hasOwn(own, pf.t) && !own[pf.t]) pf = { ...pf, t: 'rookie' }; // 限定称号は、もらった人だけ
    const word = (v, m, d) => (typeof v === 'string' && /^[a-zA-Z0-9]{1,12}$/.test(v) && need(v, m) ? v : d), o = {};
    o.t = word(pf.t, { ichi: 11, sam: 13, mlb: 14, star: 15, champ: 17, dendo: 18 }, 'rookie');
    o.uni = word(pf.uni, { black: 11, jp: 13, gold: 18 }, 'white');
    o.th = word(pf.th, { dome: 11, mlb: 14 }, 'night');
    o.num = typeof pf.num === 'string' && /^\d{1,2}$/.test(pf.num) ? pf.num : '';
    for (const k of ['po', 'ly', 'ft', 'co', 'fi', 'gr']) o[k] = Number.isInteger(pf[k]) && pf[k] >= 0 && pf[k] < 20 ? pf[k] : 0;
    // 打撃フォーム(kf=構え ff=フォロースルー)。天秤は一軍、膝つきはメジャーに行った人だけ
    o.kf = Number.isInteger(pf.kf) && pf.kf >= 0 && pf.kf < 7 && !(pf.kf === 5 && lv < 11) ? pf.kf : 0;
    o.ff = Number.isInteger(pf.ff) && pf.ff >= 0 && pf.ff < 5 && !(pf.ff === 4 && lv < 14) ? pf.ff : 0;
    o.an = Number.isFinite(pf.an) ? Math.round((pf.an % 6.2832) * 100) / 100 : null;
    if (JSON.stringify(p.pf) !== JSON.stringify(o)) { p.pf = o; dirty.add(id); }
    return { code: 200, body: { ok: true } };
  }
  /** ポスターに出す3つの数字。最高打率は、残っている2つの人生(いちばん上まで行った人生・最多安打の人生)のうち高いほう */
  function bestOf(p) {
    const hb = { h: p.best.h, ab: p.ba?.h?.ab || 0 }, t = p.top && avgOf(p.top) >= avgOf(hb) ? p.top : hb;
    return { h1: t.h || 0, ab: t.ab || 0, h: p.best.h, hr: p.best.hr };
  }
  /** 起動したときとプロフィール用。自分の順位と最高順位だけ(表は送らない) */
  function meOnly({ pid }, short) {
    award();
    const id = okSecret(pid) ? idOf(pid) : null, p = id && players.get(id);
    if (!p) return { code: 200, body: { ok: true } };
    return { code: 200, body: { ok: true, ...(p.hy ? { hy: p.hy } : {}), ...(p.aw ? { aw: p.aw } : {}), my: bestOf(p), ...(short ? {} : { life: mine(id).life }) } };
  }
  /** ランキングの名前から開くポスター。k は順位表に付けた公開用の番号(本人の記録IDは出さない) */
  function card({ k }) {
    if (typeof k === 'string' && k.length === 8) for (const id of players.keys()) if (id.startsWith(k)) { k = id; break; } // 表には頭の8文字だけ載せている
    const p = typeof k === 'string' ? players.get(k) : null;
    if (!p || !p.n || hidden.has(k) || odd(p) || bannedName(p.n)) return fail(404, 'この人のポスターは見られません');
    return { code: 200, body: { ok: true, name: p.n, bat: sideName(p.top), pf: p.pf || null, ...bestOf(p) } };
  }
  function top({ span, cat, pid, lite }) { // lite = 自分の順位だけでよいとき(表は送らない)
    if (!['week', 'life'].includes(span) || !(CATS.includes(cat) || (cat === 'top' && span === 'life'))) return fail(400, '部門が正しくありません');
    if (shut()) return fail(403, '2026年のランキングは締め切りました。2027シーズンは1/3 24:00に開幕します');
    const rows = board(span, cat), id = okSecret(pid) ? idOf(pid) : null;
    let rank = 0;
    const list = lite ? [] : rows.slice(0, cat === 'top' ? NINE : 50).map((r, i) => { if (!i || cat === 'top' || rows[i - 1][2] !== r[2]) rank = i + 1; return { rank, k: r[0].slice(0, 8), name: r[1], v: r[2], ...r[4], me: r[0] === id }; });
    const i = id ? rows.findIndex((r) => r[0] === id) : -1;
    return { code: 200, body: { ok: true, list, total: rows.length, me: i < 0 ? null : place(rows, i, cat === 'top'), ...(id && players.get(id)?.hy ? { hy: players.get(id).hy } : {}), ...(id && players.has(id) ? { my: bestOf(players.get(id)) } : {}), ...(id && players.has(id) && odd(players.get(id)) ? { check: true } : {}), ...(id && bannedName(players.get(id)?.n) ? { rename: true } : {}) } };
  }
  /** 到達点ごとの人数(名前は出さない)。順位に出ない人は数えない */
  function reach() {
    const n = {}; let total = 0, ended = 0;
    for (const p of players.values()) { if (!p.top || odd(p)) continue; const e = p.life?.over ? 1 : 0; total++; ended += e; const [v, l] = TREE.tops[p.top.id], c = (n[l] ??= [v, 0, 0]); c[1]++; c[2] += e; }
    return { ok: true, players: players.size, total, ended, reach: Object.entries(n).sort((a, b) => b[1][0] - a[1][0]).map(([l, [, c, e]]) => [l, c, e]) }; // [到達点, 全員, いまの人生が引退まで終わっている人]
  }
  /** 携帯回線は多くの人が同じIPになるので、ゆるめに数える */
  function limited(ip) {
    const m = Math.floor(now() / 60000), h = hits.get(ip);
    if (!h || h.m !== m) { if (hits.size > 5000) hits.clear(); hits.set(ip, { m, n: 1 }); return false; }
    return ++h.n > 240;
  }
  /** Cloudflareのつなぎっぱなしの通信から呼ぶ入口。{ code, body } を返す */
  const table = () => ({ top, name: setName, game: addGame, daily, poster: setPoster, card, awards, me: meOnly, tk: deviceTicket });
  async function call(route, b, ip) {
    if (!on || !ready) return fail(503, 'ランキングは準備中です');
    if (limited(ip)) return fail(429, '少し待ってからもう一度お試しください');
    const f = Object.hasOwn(table(), route) ? table()[route] : null;
    if (!f || !b || typeof b !== 'object') return fail(404, 'ありません');
    close();
    if (['name', 'game', 'daily', 'poster'].includes(route)) await adopt(b.pid);
    return f(b);
  }
  const pending = () => dirty.size > 0 || [...dayDirty.values()].some((x) => x.size > 0);
  const state = () => ({ on, ready, players: players.size, day: dayOf(now()), ...(lastErr ? { error: lastErr } : {}) });
  async function handle(req, res, pathname) {
    // 通信量の節約: 順位表のように長い返事は圧縮して送る
    const send = ({ code, body }) => {
      const head = { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', ...(req.headers.origin === NEW_HOME ? { 'Access-Control-Allow-Origin': NEW_HOME } : {}) };
      let out = Buffer.from(JSON.stringify(body));
      if (out.length > 600 && /\bgzip\b/.test(String(req.headers['accept-encoding'] || ''))) { out = zlib.gzipSync(out, { level: 5 }); head['Content-Encoding'] = 'gzip'; }
      return res.writeHead(code, { ...head, 'Content-Length': out.length }).end(out);
    };
    res.sendDate = false;
    const route = pathname.slice('/godaseki/api/'.length);
    if (req.method === 'OPTIONS') { res.writeHead(204, req.headers.origin === NEW_HOME ? { 'Access-Control-Allow-Origin': NEW_HOME, 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'content-type', 'Access-Control-Max-Age': '86400' } : {}).end(); return; }
    if (route === 'status') return send({ code: 200, body: { on, ready, players: players.size, day: dayOf(now()), version: (process.env.RENDER_GIT_COMMIT || '').slice(0, 7), ...(lastErr ? { error: lastErr } : {}) } });
    if (route === 'boot' && !(on && ready)) return send({ code: 200, body: { on, ready } });
    if (route === 'gl3d' && req.method === 'POST') { // 3Dにできなかった理由だけをログに残す(誰かは分からない)
      let s = '';
      for await (const c of req) { s += c; if (s.length > 600) { req.destroy(); return; } }
      if (glLog.h !== Math.floor(now() / 36e5)) { glLog.h = Math.floor(now() / 36e5); glLog.n = 0; }
      if (++glLog.n <= 60) { let b; try { b = JSON.parse(s); } catch { b = {}; } const t = (v) => String(v ?? '').replace(/[^\x20-\x7e]/g, '').slice(0, 120); log(`3D不可 ${glLog.n}件目/時: ${t(b?.why)} | webgl2=${t(b?.gl)} | ${t(req.headers['user-agent'])}`); }
      return send({ code: 200, body: { ok: true } });
    }
    if (!on || !ready) return send(fail(503, 'ランキングは準備中です'));
    const ip = String(req.headers['x-forwarded-for'] || req.socket.remoteAddress).split(',')[0].trim();
    if (limited(ip)) return send(fail(429, '少し待ってからもう一度お試しください'));
    if (route === 'reach') return send({ code: 200, body: reach() });
    if (req.method === 'POST' && ['top', 'name', 'game', 'start', 'daily', 'poster', 'card', 'boot', 'me'].includes(route)) {
      let s = '';
      for await (const c of req) { s += c; if (s.length > 2000) { send(fail(413, '大きすぎます')); req.destroy(); return; } }
      let b; try { b = JSON.parse(s); } catch { b = null; }
      if (!b || typeof b !== 'object') return send(fail(400, '読み取れませんでした'));
      if (!['top', 'card', 'start', 'boot', 'me'].includes(route)) await adopt(b.pid);
      return send({ top, name: setName, game: addGame, start: startLife, daily, poster: setPoster, card, me: meOnly, boot: (x) => ({ code: 200, body: { on, ready, day: dayOf(now()), ...meOnly(x, true).body } }) }[route](b));
    }
    return send(fail(404, 'ありません'));
  }
  return { call, final: () => (ready && shut() ? (fin ??= final()) : null), setFinal: (f) => { fin = f; }, pending, state, load, dump: () => [...players], on, start, stamp, watch, flush: () => { stamp(); return Promise.all([flush(), flushDays()]); }, handle, setName, startLife, addGame, daily, top, _players: players };
}
