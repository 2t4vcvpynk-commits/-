// KOBUSHI 3D サーバー: 静的ファイル配信 + WebSocket でのルーム対戦
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { WebSocketServer } from 'ws';
import { Room } from './public/js/shared/room.js';
import { createRank } from './godaseki-rank.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PORT = Number(process.env.PORT) || 3000;
const PUBLIC_DIR = path.join(__dirname, 'public');
const THREE_DIR = path.join(__dirname, 'node_modules', 'three', 'build');

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.ico': 'image/x-icon',
  '.glb': 'model/gltf-binary',
  '.mp3': 'audio/mpeg',
  '.webp': 'image/webp',
};

// 通信量の節約: 文字のファイルは圧縮して送り、変わっていなければ「前のでいい」(304)とだけ返す
const TEXT = /\.(html|js|css|json|svg)$/;
const packed = new Map(); // ファイル(+差し込んだホスト名) -> { stamp, raw, etag, br, gzip }
const squeeze = {
  br: (b) => new Promise((ok, ng) => zlib.brotliCompress(b, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 5, [zlib.constants.BROTLI_PARAM_SIZE_HINT]: b.length } }, (e, r) => (e ? ng(e) : ok(r)))),
  gzip: (b) => new Promise((ok, ng) => zlib.gzip(b, { level: 6 }, (e, r) => (e ? ng(e) : ok(r)))),
};
async function sendFile(req, res, file, { key = file, change = null, keep = false, age = 0 } = {}) {
  const type = MIME[path.extname(file)] || 'application/octet-stream';
  // the prop models and the home kit are large and only change with a deploy: let the browser keep them for a day
  const cache = age ? `private, max-age=${age}` : /\.(glb|mp3|webp|bin|gz)$/.test(file) || file.startsWith(THREE_DIR) ? 'public, max-age=86400' : 'no-cache';
  const same = (tag) => String(req.headers['if-none-match'] || '').split(',').some((t) => t.trim().replace(/^W\//, '') === tag.replace(/^W\//, ''));
  try {
    const st = await fs.promises.stat(file), stamp = `${st.size}-${Math.round(st.mtimeMs)}`;
    if (!TEXT.test(file)) {
      const head = { 'Content-Type': type, 'Cache-Control': cache, ETag: `W/"${stamp}"` };
      if (same(head.ETag)) { res.writeHead(304, head).end(); return; }
      const data = await fs.promises.readFile(file);
      res.writeHead(200, { ...head, 'Content-Length': data.length }).end(data);
      return;
    }
    let p = packed.get(key);
    if (!p || p.stamp !== stamp) {
      const buf = await fs.promises.readFile(file), raw = change ? Buffer.from(change(buf.toString('utf8'))) : buf;
      p = { stamp, raw, etag: `W/"${crypto.createHash('sha1').update(raw).digest('base64url')}"` };
      if (packed.size > 300) packed.clear();
      packed.set(key, p);
    }
    // 印と中身が合うときだけ長く持たせる(入れ替え中に古い中身が残らないように)
    const fixed = keep && (p.hex ??= crypto.createHash('sha1').update(p.raw).digest('hex').slice(0, 8)) === keep;
    const head = { 'Content-Type': type, 'Cache-Control': fixed ? 'public, max-age=31536000, immutable' : cache, ETag: p.etag, Vary: 'Accept-Encoding' };
    if (same(p.etag)) { res.writeHead(304, head).end(); return; }
    const want = String(req.headers['accept-encoding'] || ''), enc = /\bbr\b/.test(want) ? 'br' : /\bgzip\b/.test(want) ? 'gzip' : null;
    let body = p.raw;
    if (enc && p.raw.length > 1000) {
      body = await (p[enc] ??= squeeze[enc](p.raw));
      head['Content-Encoding'] = enc;
    }
    res.writeHead(200, { ...head, 'Content-Length': body.length }).end(body);
  } catch {
    if (!res.headersSent) res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end('Not found');
  }
}
function serveFile(req, res, baseDir, rel, keep = false) {
  const file = path.normalize(path.join(baseDir, rel));
  if (!file.startsWith(baseDir + path.sep)) {
    res.writeHead(403).end();
    return;
  }
  sendFile(req, res, file, { keep });
}

// 人生五打席のランキング(環境変数がなければ動かない)
const rank = createRank({
  url: process.env.UPSTASH_REDIS_REST_URL,
  token: process.env.UPSTASH_REDIS_REST_TOKEN,
  hide: process.env.GODASEKI_HIDE,
});
const RANK_MOVED = process.env.RANK_HERE !== '1'; // 戻すときは RANK_HERE=1
if (!RANK_MOVED) rank.start();
// 1つの通信の失敗で全員の接続が切れないように、記録だけ残して続ける
process.on('uncaughtException', (e) => console.error('予期しないエラー', e));
process.on('unhandledRejection', (e) => console.error('予期しないエラー', e));
process.on('SIGTERM', () => rank.flush().finally(() => process.exit(0)));

// 何にどれだけ通信量を使ったかを数える(起動してから。種類, 回数, MB)。/godaseki/api/usage で見られる
const used = { t: Date.now(), by: new Map() };
function count(req, res, p) {
  const s = req.socket, b0 = s.bytesWritten;
  res.on('close', () => {
    let k = p.startsWith('/onope') ? 'onope' : /^\/godaseki\/(api\/)?[\w.]{0,24}$/.test(p) && res.statusCode < 400 ? p.slice(10) || '入口' : res.statusCode >= 400 ? 'エラー' : 'ほか';
    if (res.statusCode === 304) k += ' 304';
    if (!used.by.has(k) && used.by.size > 60) k = 'ほか';
    const u = used.by.get(k) || [0, 0]; u[0]++; u[1] += Math.max(0, s.bytesWritten - b0); used.by.set(k, u);
  });
}

const server = http.createServer((req, res) => {
  // 自動巡回などから壊れたアドレスが届いても、サーバーごと落ちないようにする
  let url, pathname;
  try { url = new URL(req.url, 'http://localhost'); pathname = decodeURIComponent(url.pathname); } catch { res.writeHead(400).end(); return; }
  count(req, res, pathname);
  if (pathname === '/godaseki/api/usage') {
    const mb = (n) => Math.round(n / 1e4) / 100;
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }).end(JSON.stringify({ hours: Math.round((Date.now() - used.t) / 36e3) / 100, list: [...used.by].sort((a, b) => b[1][1] - a[1][1]).slice(0, 25).map(([k, [n, b]]) => [k, n, mb(b)]) }));
    return;
  }
  if (pathname === '/healthz') {
    res.writeHead(200, { 'Content-Type': 'text/plain' }).end('ok');
    return;
  }
  if (pathname.startsWith('/vendor/three/')) {
    serveFile(req, res, THREE_DIR, pathname.slice('/vendor/three/'.length));
    return;
  }
  if (pathname === '/onope') {
    res.writeHead(301, { Location: '/onope/' }).end();
    return;
  }
  // ランキングは Cloudflare(worker/index.js)へ引っ越した。前のページを開いたままの人には、開き直してもらう(成績は端末に残る)
  if (RANK_MOVED && pathname.startsWith('/godaseki/api/') && !pathname.endsWith('/gl3d')) {
    const st = pathname.endsWith('/status') || pathname.endsWith('/boot');
    res.sendDate = false;
    if (pathname.endsWith('/game')) { // 前のページは断られると20秒ごとに送り直すので、10分待ってもらう
      res.writeHead(429, { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' }).end('{"ok":false,"retry":600000}');
      return;
    }
    res.writeHead(st ? 200 : 503, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'Access-Control-Allow-Origin': '*' }).end(st ? '{"on":false}' : '{"ok":false,"why":"ページを開き直すと、ランキングが見られます"}');
    return;
  }
  if (pathname.startsWith('/godaseki/api/')) {
    rank.handle(req, res, pathname).catch(() => { if (!res.headersSent) res.writeHead(500).end(); });
    return;
  }
  // godaseki〜.onrender.com のように人生五打席専用のアドレスで開いたときは、最初から人生五打席を出す
  if (pathname === '/' && /^(jinsei-?)?godaseki/i.test(req.headers.host || '')) {
    res.writeHead(302, { Location: '/godaseki/' }).end();
    return;
  }
  if (pathname === '/godaseki') {
    res.writeHead(301, { Location: '/godaseki/' }).end();
    return;
  }
  if (pathname.endsWith('/')) pathname += 'index.html';
  if (pathname === '/godaseki/index.html') {
    // 人生五打席の入口: Cloudflareの本体へ案内するだけの小さなページ。リンクのカードを作る機械には説明と画像つきの方を返す
    const bot = /bot\b|crawl|spider|externalhit|facebookcatalog|whatsapp|telegram|slack|discord|line-poker|preview|embed/i.test(req.headers['user-agent'] || '');
    sendFile(req, res, path.join(PUBLIC_DIR, 'godaseki', bot ? 'card.html' : 'index.html'), { age: 21600 });
    return;
  }
  // ?v=中身の印 が付いた人生五打席のファイルは、2回目から取りに来なくてよい
  serveFile(req, res, PUBLIC_DIR, pathname.slice(1), pathname.startsWith('/godaseki/') && url.searchParams.get('v'));
});

// ---- ルーム管理 ----
const rooms = new Map();
const CODE_CHARS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';

function newCode() {
  for (;;) {
    let c = '';
    for (let i = 0; i < 4; i++) c += CODE_CHARS[Math.floor(Math.random() * CODE_CHARS.length)];
    if (!rooms.has(c)) return c;
  }
}

function leaveRoom(ws) {
  const room = ws.room;
  if (!room) return;
  room.remove(ws.player);
  ws.room = null;
  if (room.count === 0) {
    room.dispose();
    rooms.delete(room.code);
  }
}

const wss = new WebSocketServer({ noServer: true, maxPayload: 4096 });
const onopeWss = new WebSocketServer({ noServer: true, maxPayload: 65536 });

server.on('upgrade', (req, socket, head) => {
  socket.on('error', () => socket.destroy());
  let pathname;
  try { pathname = new URL(req.url, 'http://localhost').pathname; } catch { socket.destroy(); return; }
  const target = pathname === '/ws' ? wss : pathname === '/onope-ws' ? onopeWss : null;
  if (!target) {
    socket.destroy();
    return;
  }
  target.handleUpgrade(req, socket, head, (ws) => target.emit('connection', ws, req));
});

wss.on('connection', (ws) => {
  ws.isAlive = true;
  ws.room = null;
  ws.player = {
    profile: null,
    send(msg) {
      if (ws.readyState === ws.OPEN) ws.send(JSON.stringify(msg));
    },
  };
  ws.on('pong', () => { ws.isAlive = true; });

  ws.on('message', (raw) => {
    let msg;
    try {
      msg = JSON.parse(raw);
    } catch {
      return;
    }
    if (!msg || typeof msg !== 'object') return;

    switch (msg.t) {
      case 'create': {
        leaveRoom(ws);
        const room = new Room(newCode());
        rooms.set(room.code, room);
        ws.player.profile = msg.profile;
        ws.room = room;
        room.add(ws.player);
        break;
      }
      case 'join': {
        leaveRoom(ws);
        const code = String(msg.code || '').toUpperCase().trim();
        const room = rooms.get(code);
        if (!room) {
          ws.player.send({ t: 'error', msg: `ルーム「${code}」が見つかりません` });
          return;
        }
        if (room.count >= 2) {
          ws.player.send({ t: 'error', msg: 'そのルームは満員です' });
          return;
        }
        ws.player.profile = msg.profile;
        ws.room = room;
        room.add(ws.player);
        break;
      }
      case 'leave':
        leaveRoom(ws);
        break;
      case 'ping':
        ws.player.send({ t: 'pong', t0: msg.t0 });
        break;
      default:
        if (ws.room) ws.room.handle(ws.player, msg);
    }
  });

  ws.on('close', () => leaveRoom(ws));
});

// タイムアップ判定
setInterval(() => {
  const now = Date.now();
  for (const room of rooms.values()) room.tick(now);
}, 200);

// ---- ワンオペ食堂: ルーム中継 (各自の入力をそのまま相手に配るだけ。ゲームの計算は両者の端末でロックステップ) ----
const onopeRooms = new Map();
const ONOPE_MAX_PEERS = 6; // 2人 + 切れたばかりの古い接続
let onopeSeq = 0;

function onopeBroadcastPeers(room) {
  const peers = [...room].map((c) => ({ peer: c.peerId, presence: c.presence }));
  const data = JSON.stringify({ t: 'peers', peers });
  for (const c of room) if (c.readyState === c.OPEN) c.send(data);
}

function onopeLeave(ws) {
  const room = ws.onopeRoom;
  if (!room) return;
  room.delete(ws);
  ws.onopeRoom = null;
  if (room.size === 0) onopeRooms.delete(ws.onopeRoomName);
  else onopeBroadcastPeers(room);
}

onopeWss.on('connection', (ws) => {
  ws.isAlive = true;
  ws.peerId = `p${++onopeSeq}`;
  ws.presence = null;
  ws.onopeRoom = null;
  ws.on('pong', () => { ws.isAlive = true; });
  ws.on('message', (raw) => {
    let msg;
    try {
      msg = JSON.parse(raw);
    } catch {
      return;
    }
    if (!msg || typeof msg !== 'object') return;
    // 端末側の「つながっているか」の確認 (スマホは切れたソケットを生きているように見せることがある)
    if (msg.t === 'ping') {
      ws.send('{"t":"pong"}');
      return;
    }
    if (msg.t === 'join') {
      if (ws.onopeRoom) return;
      const name = String(msg.room || '').slice(0, 32);
      if (!/^(ope-\d{4}|opw-[a-z0-9]{12})$/.test(name)) return; // 番号の部屋 / ふたりのワールドの部屋
      let room = onopeRooms.get(name);
      if (!room) onopeRooms.set(name, (room = new Set()));
      if (room.size >= ONOPE_MAX_PEERS) {
        ws.send(JSON.stringify({ t: 'full' }));
        return;
      }
      room.add(ws);
      ws.onopeRoom = room;
      ws.onopeRoomName = name;
      ws.send(JSON.stringify({ t: 'joined', id: ws.peerId }));
      onopeBroadcastPeers(room);
      return;
    }
    const room = ws.onopeRoom;
    if (!room) return;
    if (msg.t === 'presence') {
      ws.presence = msg.data ?? null;
      onopeBroadcastPeers(room);
    } else if (msg.t === 'emit' && typeof msg.topic === 'string' && msg.topic.length <= 16) {
      const data = JSON.stringify({ t: 'msg', topic: msg.topic, peer: ws.peerId, data: msg.data });
      for (const c of room) if (c !== ws && c.readyState === c.OPEN) c.send(data);
    }
  });
  ws.on('close', () => onopeLeave(ws));
});

// 切断検知
setInterval(() => {
  for (const ws of [...wss.clients, ...onopeWss.clients]) {
    if (!ws.isAlive) {
      ws.terminate();
      continue;
    }
    ws.isAlive = false;
    ws.ping();
  }
}, 20000);

// Renderの中継は接続を使い回す。Nodeの初期値(5秒)で先に切ると、ときどき502になる
server.keepAliveTimeout = 120000;
server.headersTimeout = 125000;
server.on('error', (e) => { console.error(e); process.exit(1); });
server.listen(PORT, () => {
  console.log(`KOBUSHI 3D サーバー起動: http://localhost:${PORT}`);
  console.log(`ワンオペ食堂: http://localhost:${PORT}/onope/`);
});
