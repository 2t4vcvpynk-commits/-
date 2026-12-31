// 人生五打席のランキング(Cloudflare)。計算は godaseki-rank.js、保存先は今までと同じ Upstash。
// 1日10万回の無料枠に収めるため、用事のある人だけがつなぎ、1本の接続で何度もやり取りする(受け取り20通で1回と数えられる)
import { DurableObject } from 'cloudflare:workers';
import { createRank } from '../godaseki-rank.js';

const FLUSH = 20e3; // 変わった記録をまとめて書くまでの時間
const IDLE = 90e3;  // 黙っている接続を切るまでの時間

export class Rank extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.rank = createRank({ url: env.UPSTASH_REDIS_REST_URL, token: env.UPSTASH_REDIS_REST_TOKEN, hide: env.GODASEKI_HIDE || '', manual: true, ...(env.SHIFT ? { now: () => Date.now() + Number(env.SHIFT) } : {}) });
    this.born = Date.now(); this.conns = new Map(); this.n = { conn: 0, msg: 0, max: 0, http: 0, by: {} }; this.alarmAt = 0; this.stampAt = 0;
    this.up = this.ctx.storage.get('final:26').then((f) => { if (f) { this.rank.setFinal(f); this.kept = true; } }).then(() => this.rank.start()).then(() => this.backup()).catch((e) => console.error('起動', e));
  }
  /** 1日1回、全員分の控えをここにも残す(2日分) */
  async backup() {
    const d = this.rank.state().day, k = `bk:${d % 2}`;
    if ((await this.ctx.storage.get(k))?.day === d) return;
    const all = JSON.stringify(this.rank.dump()), step = 6e5, parts = Math.ceil(all.length / step);
    for (let i = 0; i < parts; i++) await this.ctx.storage.put(`${k}:${i}`, all.slice(i * step, (i + 1) * step));
    await this.ctx.storage.put(k, { day: d, parts, players: this.rank.state().players });
  }
  /** 2026年の最後の順位表を、締め切ったときに一度だけ残す(歴代の表示や称号に使う) */
  async keep() {
    if (this.kept) return; const f = this.rank.final(); if (!f) return;
    this.kept = true; if (!(await this.ctx.storage.get('final:26'))) { await this.ctx.storage.put('final:26', { t: Date.now(), ...f }); console.log('[2026年の順位表を保存]'); }
  }
  async save() {
    if (Date.now() - this.stampAt > 60e3) { this.stampAt = Date.now(); this.rank.stamp(); this.rank.watch(); await this.keep(); }
    if (this.rank.pending()) await this.rank.flush();
  }
  async later() { // 書き込みの予約。接続が全部切れても、予約が残っていれば必ず動く
    if (!this.rank.pending() || this.alarmAt > Date.now()) return;
    this.alarmAt = Date.now() + FLUSH; await this.ctx.storage.setAlarm(this.alarmAt);
  }
  async alarm() {
    this.alarmAt = 0; await this.up; await this.save();
    if (Date.now() - this.born > 6e4 && !this.re) { this.re = 1; await this.rank.load().catch(() => {}); } // 引っ越し直後に前のサーバーが書いた分を拾う
    const t = Date.now(); for (const [ws, c] of this.conns) if (t - c.t > IDLE) { try { ws.close(1000, 'idle'); } catch {} this.conns.delete(ws); }
    await this.later();
  }
  async fetch(req) {
    if (new URL(req.url).pathname === '/api/status') {
      await Promise.race([this.up, new Promise((z) => setTimeout(z, 8000))]);
      return Response.json({ ...this.rank.state(), open: this.conns.size, ...this.n, hours: Math.round((Date.now() - this.born) / 36e3) / 100, version: this.env.CF_VERSION?.id?.slice(0, 8) }, { headers: { 'Cache-Control': 'no-store' } });
    }
    if (req.method === 'POST') { // つなぎっぱなしの通信が使えない人の予備。1回ごとに1と数えられる
      this.n.http++; const t = await req.text(); let m; try { m = t.length < 3000 ? JSON.parse(t) : null; } catch { m = null; }
      if (!m || typeof m.r !== 'string') return new Response('', { status: 400 });
      return Response.json(await this.answer(m, req.headers.get('cf-connecting-ip') || ''), { headers: { 'Cache-Control': 'no-store' } });
    }
    const [mine, ws] = Object.values(new WebSocketPair()), c = { t: Date.now(), ip: this.env.LOCAL === '1' ? String(Math.random()) : req.headers.get('cf-connecting-ip') || '' };
    ws.accept(); this.conns.set(ws, c); this.n.conn++; this.n.max = Math.max(this.n.max, this.conns.size);
    ws.addEventListener('message', (e) => this.talk(ws, c, e.data));
    const bye = () => this.conns.delete(ws); ws.addEventListener('close', bye); ws.addEventListener('error', bye);
    return new Response(null, { status: 101, webSocket: mine });
  }
  async talk(ws, c, data) {
    c.t = Date.now(); this.n.msg++;
    let m; try { m = typeof data === 'string' && data.length < 3000 ? JSON.parse(data) : null; } catch { m = null; }
    if (!m || !Number.isInteger(m.i) || typeof m.r !== 'string') { ws.close(1008, 'bad'); this.conns.delete(ws); return; }
    const x = await this.answer(m, c.ip);
    try { ws.send(JSON.stringify({ i: m.i, ...x })); } catch {}
  }
  async answer(m, ip) {
    const k = m.r + (m.b?.log && m.r === 'daily' ? '+' : m.b?.lite ? '-' : ''); if (k.length < 12) this.n.by[k] = (this.n.by[k] || 0) + 1;
    try {
      await Promise.race([this.up, new Promise((z) => setTimeout(z, 12000))]);
      const x = await this.rank.call(m.r, m.b, ip); if (!this.kept) await this.keep(); await this.later(); return { code: x.code, ...x.body };
    } catch (e) { console.error(m.r, e); return { code: 500, ok: false, why: 'うまくいきませんでした。少し待ってからもう一度お試しください' }; }
  }
}

const OK = /^https:\/\/godaseki\.(2rzr7tbc4z\.workers\.dev|onrender\.com)$/;
export default {
  async fetch(req, env) {
    const { pathname } = new URL(req.url);
    const rank = () => env.RANK.get(env.RANK.idFromName('main'), { locationHint: 'apac' });
    if (pathname === '/api/status') return rank().fetch(req);
    if (pathname === '/api/ws') {
      if (req.method === 'POST') return OK.test(req.headers.get('Origin') || '') || env.LOCAL === '1' ? rank().fetch(req) : new Response('', { status: 403 });
      if (req.headers.get('Upgrade') !== 'websocket') return new Response('', { status: 426 });
      if (!OK.test(req.headers.get('Origin') || '') && env.LOCAL !== '1') return new Response('', { status: 403 });
      return rank().fetch(req);
    }
    return new Response('Not found', { status: 404 });
  },
};
