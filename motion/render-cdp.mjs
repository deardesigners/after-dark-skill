// node render-cdp.mjs <poster.html> <outDir> <variant b|c> [comma-separated times for stills]
// Same job as render.mjs, without puppeteer: drives headless Chrome over the DevTools protocol.
import { spawn } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import { mkdirSync, writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const [html, outDir, v, stills] = process.argv.slice(2);
const FPS = 30, PORT = 9337;
mkdirSync(outDir, { recursive: true });
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${PORT}`, '--allow-file-access-from-files', '--hide-scrollbars', `--user-data-dir=${mkdtempSync(join(tmpdir(), 'cdp-'))}`, 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let target;
for (let i = 0; i < 50 && !target; i++) { await sleep(200); try { target = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find((t) => t.type === 'page'); } catch {} }
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const pending = new Map();
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } };
const send = (method, params = {}) => new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = async (expression) => (await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true })).result?.result?.value;
await send('Emulation.setDeviceMetricsOverride', { width: 1520, height: 1900, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: pathToFileURL(html).href + `?v=${v}&manual` });
for (let i = 0; i < 150; i++) { await sleep(200); if (await evalJs('window.ready === true')) break; }
const LOOP = await evalJs('window.LOOP');
const [PW, PH] = JSON.parse(await evalJs('JSON.stringify(window.SIZE || [1520, 1900])'));   // a variant may set its own page size
if (PW !== 1520 || PH !== 1900) await send('Emulation.setDeviceMetricsOverride', { width: PW, height: PH, deviceScaleFactor: 1, mobile: false });
const shot = async (t, path) => { await evalJs(`window.setTime(${t})`); const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 95 }); writeFileSync(path, Buffer.from(r.result.data, 'base64')); };
if (stills) for (const t of stills.split(',').map(Number)) await shot(t, `${outDir}/still-${v}-${t.toFixed(2)}.jpg`);
else for (let f = 0; f < Math.round(FPS * LOOP); f++) await shot(f / FPS, `${outDir}/${v}-${String(f).padStart(4, '0')}.jpg`);
ws.close(); chrome.kill();
console.log('done', v, LOOP);
