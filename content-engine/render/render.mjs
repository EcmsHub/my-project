#!/usr/bin/env node
// EcomsHub design renderer.
// Turns a post spec (JSON) into on-brand JPEG slides (1080x1350) and, for reels,
// an MP4 (1080x1920, H.264 + silent AAC) built from timed scenes.
//
//   node render/render.mjs specs/2026-12-07-noon.json
//
// Spec shape:
// {
//   "id": "2026-12-07-noon",
//   "slides": [ { "variant": "dark|light", "tag": "...", "headline": "Line one\n*accent*", "body": "...", "num": "01", "cta": "Comment AUDIT" } ],
//   "reel":   { "scenes": [ { "seconds": 3, "tag": "...", "headline": "...", "body": "...", "variant": "dark" } ] }
// }
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, mkdirSync, rmSync, existsSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, "..");
const OUT = join(ROOT, "designs");
const dataUri = f => "data:image/png;base64," + readFileSync(join(ROOT, f)).toString("base64");
const LOGO_WHITE = dataUri("brand/logo-horizontal-white.png");
const ICON = dataUri("brand/logo-icon.png");

const esc = (s = "") => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
// "*word*" becomes the coral accent, "\n" a line break
const rich = (s = "") => esc(s).replace(/\*(.+?)\*/g, "<b>$1</b>").replace(/\n/g, "<br>");

const CSS = (w, h) => `
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:${w}px;height:${h}px;overflow:hidden}
body{font-family:"Manrope",sans-serif;position:relative}
.dark{color:#E9F6F8;background:
  radial-gradient(900px 600px at 85% 8%, rgba(32,146,166,.35), transparent 60%),
  radial-gradient(700px 500px at 10% 95%, rgba(201,180,138,.18), transparent 60%),
  linear-gradient(165deg,#2E3D45 0%,#0E1C29 55%,#07111D 100%)}
.light{color:#1B2A33;background:
  radial-gradient(800px 600px at 90% 0%, rgba(32,146,166,.14), transparent 60%),
  linear-gradient(170deg,#EEF3F6 0%,#DCE4EA 60%,#CBD7DF 100%)}
.grid{position:absolute;inset:0;opacity:.07;background-image:linear-gradient(currentColor 1px,transparent 1px),linear-gradient(90deg,currentColor 1px,transparent 1px);background-size:72px 72px;-webkit-mask-image:linear-gradient(180deg,#000,transparent 70%)}
.wrap{position:absolute;inset:0;padding:72px 80px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center}
.pill{border:1.5px solid currentColor;opacity:.8;border-radius:999px;padding:10px 26px;font:500 22px "Sora";letter-spacing:.16em;text-transform:uppercase}
.arrow{width:46px;height:46px;opacity:.7}
.num{font:200 190px/1 "Sora";color:#C9B48A;margin-top:auto}
h1{font:200 112px/1.02 "Sora";text-transform:uppercase;letter-spacing:-.01em;margin-top:auto}
.num + h1{margin-top:20px}
h1 b{font-weight:400;color:#F16241}
.light h1 b{color:#D9512F}
.body{font:400 38px/1.42 "Manrope";opacity:.82;margin-top:34px;max-width:880px}
.glass{margin-top:50px;padding:30px 34px;border-radius:22px;font:600 34px/1.35 "Sora";
  background:linear-gradient(135deg,rgba(255,255,255,.14),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.22)}
.light .glass{background:rgba(255,255,255,.55);border-color:rgba(255,255,255,.9)}
.cta{color:#F16241}
.foot{display:flex;justify-content:space-between;align-items:center;margin-top:44px;font:500 24px "Manrope";opacity:.85}
.foot .gap{margin-top:auto}
.logo{height:84px}
.icon{height:72px}
.count{font:500 22px "Sora";letter-spacing:.1em;opacity:.6}
`;

function slideHTML(s, i, total, w = 1080, h = 1350) {
  const variant = s.variant || (i === 0 || i === total - 1 ? "dark" : "light");
  const logo = variant === "dark" ? `<img class="logo" src="${LOGO_WHITE}">` : `<img class="icon" src="${ICON}">`;
  const swipe = total > 1 && i < total - 1 ? `<span class="count">${i + 1} / ${total}  →</span>` : `<span class="count">ecomshub.com</span>`;
  return `<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@200;300;400;600&family=Manrope:wght@400;500;600&display=swap">
<style>${CSS(w, h)}</style></head>
<body class="${variant}"><div class="grid"></div><div class="wrap">
  <div class="top"><span class="pill">${esc(s.tag || "")}</span>
    <svg class="arrow" viewBox="0 0 46 46" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 8L38 38M38 16V38H16"/></svg></div>
  ${s.num ? `<div class="num">${esc(s.num)}</div>` : ""}
  <h1>${rich(s.headline)}</h1>
  ${s.body ? `<p class="body">${rich(s.body)}</p>` : ""}
  ${s.cta ? `<div class="glass">${rich(s.cta)}</div>` : ""}
  <div class="foot" style="margin-top:70px">${logo}${swipe}</div>
</div></body></html>`;
}

function reelHTML(scenes) {
  const total = scenes.reduce((a, s) => a + s.seconds, 0);
  let t = 0;
  const blocks = scenes.map((s, i) => {
    const start = t; t += s.seconds;
    const last = i === scenes.length - 1;
    return `<section class="scene ${s.variant || "dark"}" style="--start:${start}s;--dur:${s.seconds}s">
      <div class="grid"></div><div class="wrap">
        <div class="top"><span class="pill a1">${esc(s.tag || "")}</span>
          <svg class="arrow" viewBox="0 0 46 46" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 8L38 38M38 16V38H16"/></svg></div>
        <h1 class="a2">${rich(s.headline)}</h1>
        ${s.body ? `<p class="body a3">${rich(s.body)}</p>` : ""}
        ${last ? `<img class="endlogo a3" src="${LOGO_WHITE}">` : ""}
      </div></section>`;
  }).join("");
  return `<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@200;300;400;600&family=Manrope:wght@400;500;600&display=swap">
<style>${CSS(1080, 1920)}
.scene{position:absolute;inset:0;opacity:0;animation:show var(--dur) linear var(--start) both}
.scene h1{font-size:118px;margin-top:auto}
.scene .body{font-size:40px}
.scene .wrap{padding:120px 90px 380px}
.endlogo{height:120px;width:auto;align-self:flex-start;margin-top:50px}
@keyframes show{0%{opacity:0}4%{opacity:1}96%{opacity:1}100%{opacity:0}}
.a1,.a2,.a3{animation:rise .8s cubic-bezier(.2,.7,.2,1) both}
.a1{animation-delay:calc(var(--start) + .1s)}
.a2{animation-delay:calc(var(--start) + .3s)}
.a3{animation-delay:calc(var(--start) + .7s)}
@keyframes rise{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
.bar{position:absolute;left:0;bottom:0;height:10px;background:#F16241;animation:grow ${total}s linear both}
@keyframes grow{from{width:0}to{width:100%}}
</style></head><body class="dark">${blocks}<div class="bar"></div></body></html>`;
}

async function main() {
  const specPath = process.argv[2];
  if (!specPath) { console.error("usage: render.mjs <spec.json>"); process.exit(1); }
  const spec = JSON.parse(readFileSync(specPath, "utf8"));
  const dir = join(OUT, spec.id);
  mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch();
  const outputs = [];

  if (spec.slides?.length) {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    for (const [i, s] of spec.slides.entries()) {
      await page.setContent(slideHTML(s, i, spec.slides.length), { waitUntil: "networkidle" });
      await page.evaluate(() => document.fonts.ready);
      const file = join(dir, `slide-${String(i + 1).padStart(2, "0")}.jpg`);
      await page.screenshot({ path: file, type: "jpeg", quality: 92 });
      outputs.push(file);
    }
    await page.close();
  }

  if (spec.reel?.scenes?.length) {
    const fps = 24;
    const total = spec.reel.scenes.reduce((a, s) => a + s.seconds, 0);
    const frames = join(dir, "frames");
    rmSync(frames, { recursive: true, force: true }); mkdirSync(frames);
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    await page.setContent(reelHTML(spec.reel.scenes), { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(() => document.getAnimations().forEach(a => a.pause()));
    for (let f = 0; f < total * fps; f++) {
      const ms = (f / fps) * 1000;
      await page.evaluate(ms => document.getAnimations().forEach(a => { a.currentTime = ms; }), ms);
      await page.screenshot({ path: join(frames, `${String(f).padStart(5, "0")}.png`) });
    }
    await page.close();
    const mp4 = join(dir, "reel.mp4");
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(fps), "-i", join(frames, "%05d.png"),
      "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
      "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-b:v", "4M", "-maxrate", "5M", "-bufsize", "8M",
      "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", mp4]);
    rmSync(frames, { recursive: true, force: true });
    // cover image = first scene at 1.5 s
    outputs.push(mp4);
  }

  await browser.close();
  console.log(JSON.stringify({ id: spec.id, outputs: outputs.map(p => p.slice(ROOT.length + 1)) }, null, 2));
}

main().catch(e => { console.error(e); process.exit(1); });
