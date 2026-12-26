// ワンオペ食堂: claude.ai の room 機能と同じ形の API を WebSocket 中継サーバーで提供する。
// 接続が切れても(電波・着信・画面ロック・サーバーの入れ替え)、同じ相手として自動でつなぎ直す
(() => {
  const WS_URL = `${location.protocol === 'https:' ? 'wss' : 'ws'}://${location.host}/onope-ws`;

  function join(name) {
    return new Promise((resolve, reject) => {
      const cid = 'c' + Math.random().toString(36).slice(2) + Date.now().toString(36); // この画面の名札(つなぎ直しても変わらない)
      const topics = new Map();
      const peerCbs = [];
      let ws = null, me = null, first = true, closed = false, pres = null, peers = [], ids = new Map(), wait = 300, timer = 0, lastPong = 0, pongs = false;

      const list = () => {
        const L = new Map();
        peers.forEach((p) => { const k = p.peer === me ? cid : (p.presence && p.presence.cid) || p.peer; L.set(k, { peer: k, presence: p.presence, sameTab: k === cid }); });
        return { peers: [...L.values()] };
      };
      const firePeers = () => { const ch = list(); peerCbs.forEach((cb) => { try { cb(ch); } catch (e) { console.error(e); } }); };
      const send = (msg) => {
        if (!ws || !me || ws.readyState !== WebSocket.OPEN) return Promise.reject(Object.assign(new Error('closed'), { code: 'closed' }));
        ws.send(JSON.stringify(msg));
        return Promise.resolve();
      };
      const sendPresence = () => send({ t: 'presence', data: Object.assign({}, pres, { cid }) });

      const room = {
        get online() { return !!me; },
        presence: (data) => { pres = data; return sendPresence(); },
        emit: (topic, data) => send({ t: 'emit', topic, data }),
        on(topic, cb) {
          if (!topics.has(topic)) topics.set(topic, []);
          topics.get(topic).push(cb);
          return () => { const a = topics.get(topic); a.splice(a.indexOf(cb), 1); };
        },
        onPeers(cb) {
          peerCbs.push(cb);
          if (me) cb(list());
          return () => peerCbs.splice(peerCbs.indexOf(cb), 1);
        },
        leave() { closed = true; clearTimeout(timer); clearInterval(beat); document.removeEventListener('visibilitychange', check); if (ws) ws.close(); return Promise.resolve(); },
      };

      const again = () => { if (closed || timer) return; timer = setTimeout(() => { timer = 0; open(); }, wait); wait = Math.min(2000, wait * 1.6); };
      const lost = (w) => { if (w !== ws) return; ws = null; me = null; if (!closed) again(); };
      function open() {
        const w = ws = new WebSocket(WS_URL);
        const born = performance.now();
        lastPong = born;
        w.onopen = () => w.send(JSON.stringify({ t: 'join', room: name }));
        w.onclose = w.onerror = () => {
          if (w !== ws) return;
          if (first) { ws = null; closed = true; clearInterval(beat); reject(Object.assign(new Error('connect'), { code: 'connect' })); return; }
          lost(w);
        };
        w.onmessage = (ev) => {
          if (w !== ws) return;
          let m;
          try { m = JSON.parse(ev.data); } catch { return; }
          if (m.t === 'pong') { pongs = true; lastPong = performance.now(); }
          else if (m.t === 'joined') {
            me = m.id; wait = 300; lastPong = performance.now();
            if (first) { first = false; resolve(room); } else sendPresence().catch(() => {});
          } else if (m.t === 'full') {
            if (first) { closed = true; clearInterval(beat); reject(Object.assign(new Error('full'), { code: '満員' })); }
            w.close();
          } else if (m.t === 'peers') {
            // 相手がつなぎ直した直後は、名札がまだ届いていないことがある
            peers = m.peers; ids = new Map(peers.map((p) => [p.peer, (p.presence && p.presence.cid) || p.peer])); firePeers();
          } else if (m.t === 'msg') {
            (topics.get(m.topic) || []).forEach((cb) => {
              try { cb({ peer: ids.get(m.peer) || m.peer, sameTab: m.peer === me, data: m.data }); } catch (e) { console.error(e); }
            });
          }
        };
      }
      // 生きているかを自分で確かめる。返事が来ない接続は捨てて、すぐつなぎ直す
      const check = () => {
        if (closed || document.hidden) return;
        const now = performance.now();
        if (ws && now - lastPong > (pongs ? 5000 : 12000) && (pongs || ws.readyState !== WebSocket.OPEN)) { const w = ws; lost(w); try { w.close(); } catch { /* 済み */ } return; }
        if (!ws) { if (timer) { clearTimeout(timer); timer = 0; } if (!first) open(); return; }
        if (me && ws.readyState === WebSocket.OPEN) ws.send('{"t":"ping"}');
      };
      let seen = performance.now();
      const beat = setInterval(() => {
        const now = performance.now();
        if (now - seen > 4000) lastPong = Math.max(lastPong, now - 3000); // 画面が止まっていた間は数えない: 2秒だけ返事を待つ
        seen = now; check();
      }, 1500);
      document.addEventListener('visibilitychange', check);
      open();
    });
  }

  const api = { join };
  window.claude = window.claude || {};
  window.claude.use = (cap) => (cap === 'room' ? Promise.resolve(api) : Promise.reject(new Error('unsupported')));
})();
