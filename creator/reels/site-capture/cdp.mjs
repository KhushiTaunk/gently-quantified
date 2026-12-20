// Minimal Chrome DevTools Protocol client for headless capture (Node 22: global WebSocket + fetch).
import { spawn } from 'node:child_process';
import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
export async function launch({ port = +(process.env.CDP_PORT || 9333), width = 864, height = 880 } = {}) {
  const dir = mkdtempSync(join(tmpdir(), 'gqcap-'));
  const proc = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--mute-audio',
    '--remote-debugging-port=' + port, '--user-data-dir=' + dir, '--window-size=' + width + ',' + height, '--no-first-run', '--no-default-browser-check', 'about:blank'], { stdio: 'ignore' });
  let target;
  for (let i = 0; i < 80; i++) { try { const l = await (await fetch('http://127.0.0.1:' + port + '/json')).json(); target = l.find(x => x.type === 'page'); if (target) break; } catch (e) {} await new Promise(r => setTimeout(r, 150)); }
  if (!target) throw new Error('chrome did not start');
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let id = 0; const pending = new Map(), waiters = new Map();
  ws.onmessage = ev => { const m = JSON.parse(ev.data);
    if (m.id) { const p = pending.get(m.id); pending.delete(m.id); if (p) (m.error ? p.rej(new Error(m.error.message)) : p.res(m.result)); }
    else if (m.method) { const w = waiters.get(m.method); if (w && w.length) w.shift()(m.params); } };
  const send = (method, params = {}) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params })); });
  const once = method => new Promise(res => { if (!waiters.has(method)) waiters.set(method, []); waiters.get(method).push(res); });
  const ev = async (expression, awaitPromise = false) => { const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise });
    if (r.exceptionDetails) throw new Error('page error: ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text) + ' in ' + expression.slice(0, 120)); return r.result.value; };
  const close = () => { try { ws.close(); } catch (e) {} proc.kill('SIGKILL'); };
  return { send, once, ev, close };
}
