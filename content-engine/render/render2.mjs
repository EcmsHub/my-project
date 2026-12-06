#!/usr/bin/env node
// EcomsHub renderer v2: photo-led designs and stock-footage reels.
//
//   node render/render2.mjs specs/<id>.json
//
// Slides (1080x1350 JPEG). Each slide picks a layout:
//   hero        full-bleed photo, headline at the bottom (cover slides)
//   glass-list  photo background, headline on top, glass cards with points
//   split       photo panel on top, number + headline + body below on mist
//   stat        mist background, one big coral number, small photo
//   cta         blurred photo, glass card with the call to action and logo
// Slide fields: layout, photo (local path or https URL), tag, headline ("*accent*", "\n"),
//               body, items [{title, text}], num, stat, cta
//
// Reels (1080x1920 MP4, H.264 + AAC): reel.scenes = [{clip, start, seconds, tag, headline, body}]
// Each scene is a real video clip, colour-graded, with a branded text overlay.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFileSync, mkdirSync, rmSync, existsSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join, resolve, isAbsolute } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(HERE, "..");
const OUT = join(ROOT, "designs");
const b64 = (p, type) => `data:${type};base64,` + readFileSync(p).toString("base64");
const LOGO_WHITE = b64(join(ROOT, "brand/logo-horizontal-white.png"), "image/png");
const LOGO_COLOR = b64(join(ROOT, "brand/logo-stacked-color.png"), "image/png");
const ICON = b64(join(ROOT, "brand/logo-icon.png"), "image/png");

const esc = (s = "") => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const rich = (s = "") => esc(s).replace(/\*([\s\S]+?)\*/g, "<b>$1</b>").replace(/\n/g, "<br>");
const ARROW = `<svg class="arrow" viewBox="0 0 46 46" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 8L38 38M38 16V38H16"/></svg>`;

function photoSrc(p, specDir) {
  if (!p) return "";
  if (/^https:\/\//.test(p)) return p;
  const full = isAbsolute(p) ? p : resolve(specDir, p);
  return b64(full, "image/jpeg");
}

const BASE = `
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:"Manrope",sans-serif;color:#E9F6F8;background:#07111D;position:relative}
.ph{position:absolute;inset:0;background-size:cover;background-position:center;filter:saturate(.78) contrast(1.06) brightness(.9)}
.tint{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,28,41,.25),rgba(32,146,166,.10) 40%,rgba(7,17,29,.0))}
.top{position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.pill{border:1.5px solid currentColor;border-radius:999px;padding:9px 24px;font:500 21px "Sora";letter-spacing:.16em;text-transform:uppercase;backdrop-filter:blur(6px);background:rgba(7,17,29,.18)}
.arrow{width:44px;height:44px;opacity:.85}
h1{font:200 96px/1.02 "Sora";text-transform:uppercase;letter-spacing:-.01em}
h1 b{font-weight:400;color:#F16241}
.body{font:400 32px/1.42 "Manrope";opacity:.88;max-width:860px}
.logo{height:76px}
.icon{height:64px}
.glass{background:linear-gradient(135deg,rgba(255,255,255,.16),rgba(255,255,255,.05));border:1px solid rgba(255,255,255,.26);border-radius:24px;backdrop-filter:blur(14px)}
.foot{position:absolute;left:72px;right:72px;bottom:60px;display:flex;justify-content:space-between;align-items:center;font:500 22px "Sora";letter-spacing:.08em;z-index:5}
.light{background:linear-gradient(170deg,#EEF3F6,#DCE4EA 60%,#CBD7DF);color:#1B2A33}
.light h1 b{color:#D9512F}
`;

const LAYOUTS = {
  hero: (s, src, i, n) => `
    <div class="ph" style="background-image:url('${src}')"></div><div class="tint"></div>
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,17,29,.35) 0%,rgba(7,17,29,0) 30%,rgba(7,17,29,.55) 58%,rgba(7,17,29,.95) 100%)"></div>
    <div class="top"><span class="pill">${esc(s.tag)}</span>${ARROW}</div>
    <div style="position:absolute;left:72px;right:72px;bottom:190px;z-index:5">
      <h1>${rich(s.headline)}</h1>
      ${s.body ? `<p class="body" style="margin-top:28px">${rich(s.body)}</p>` : ""}
    </div>
    <div class="foot"><img class="logo" src="${LOGO_WHITE}"><span>${n > 1 ? "SWIPE  →" : "ECOMSHUB.COM"}</span></div>`,

  "glass-list": (s, src) => `
    <div class="ph" style="background-image:url('${src}')"></div>
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,17,29,.88) 0%,rgba(7,17,29,.55) 38%,rgba(7,17,29,.72) 70%,rgba(7,17,29,.95) 100%)"></div>
    <div class="top"><span class="pill">${esc(s.tag)}</span>${ARROW}</div>
    <div style="position:absolute;left:72px;right:72px;top:170px;z-index:5">
      <h1 style="font-size:84px">${rich(s.headline)}</h1>
      ${s.body ? `<p class="body" style="margin-top:22px;font-size:28px">${rich(s.body)}</p>` : ""}
    </div>
    <div style="position:absolute;left:72px;right:72px;bottom:170px;display:flex;flex-direction:column;gap:16px;z-index:5">
      ${(s.items || []).map((it, k) => `<div class="glass" style="display:flex;gap:26px;align-items:center;padding:26px 30px">
        <span style="font:300 52px 'Sora';color:#C9B48A;width:70px;flex:none">${String(k + 1).padStart(2, "0")}</span>
        <div><div style="font:600 30px 'Sora'">${rich(it.title)}</div>${it.text ? `<div style="font:400 23px/1.4 'Manrope';opacity:.8;margin-top:4px">${rich(it.text)}</div>` : ""}</div></div>`).join("")}
    </div>
    <div class="foot"><img class="logo" src="${LOGO_WHITE}"><span style="color:#F16241">${esc(s.cta || "ECOMSHUB.COM")}</span></div>`,

  split: (s, src, i, n) => `
    <div class="light" style="position:absolute;inset:0"></div>
    <div style="position:absolute;left:44px;right:44px;top:44px;height:690px;border-radius:30px;overflow:hidden">
      <div class="ph" style="background-image:url('${src}')"></div>
      <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,17,29,.35),rgba(7,17,29,0) 40%)"></div>
      <div class="top" style="top:28px;left:30px;right:30px;color:#E9F6F8"><span class="pill">${esc(s.tag)}</span>${ARROW}</div>
    </div>
    <div style="position:absolute;left:72px;right:72px;top:775px;color:#1B2A33">
      <div style="display:flex;align-items:flex-end;gap:26px">
        ${s.num ? `<span style="font:200 150px/0.8 'Sora';color:#B59A66">${esc(s.num)}</span>` : ""}
        <h1 style="font-size:80px;color:#1B2A33">${rich(s.headline)}</h1>
      </div>
      ${s.body ? `<p class="body" style="margin-top:26px;font-size:31px;color:#2E3D45">${rich(s.body)}</p>` : ""}
    </div>
    <div class="foot" style="color:#2E3D45"><img class="icon" src="${ICON}"><span style="opacity:.55">${i + 1} / ${n}  →</span></div>`,

  stat: (s, src, i, n) => `
    <div class="light" style="position:absolute;inset:0"></div>
    <div style="position:absolute;right:44px;top:44px;width:430px;height:540px;border-radius:30px;overflow:hidden"><div class="ph" style="background-image:url('${src}')"></div></div>
    <div class="top" style="color:#2E3D45;right:auto"><span class="pill" style="background:rgba(255,255,255,.5)">${esc(s.tag)}</span></div>
    <div style="position:absolute;left:72px;right:72px;bottom:190px;color:#1B2A33">
      <div style="font:200 230px/0.9 'Sora';color:#D9512F;letter-spacing:-.03em">${esc(s.stat)}</div>
      <h1 style="font-size:70px;margin-top:20px;color:#1B2A33">${rich(s.headline)}</h1>
      ${s.body ? `<p class="body" style="margin-top:22px;font-size:30px;color:#2E3D45">${rich(s.body)}</p>` : ""}
    </div>
    <div class="foot" style="color:#2E3D45"><img class="icon" src="${ICON}"><span style="opacity:.55">${i + 1} / ${n}  →</span></div>`,

  cta: (s, src) => `
    <div class="ph" style="background-image:url('${src}');filter:blur(18px) saturate(.7) brightness(.55);transform:scale(1.1)"></div>
    <div style="position:absolute;inset:0;background:radial-gradient(800px 600px at 50% 40%,rgba(32,146,166,.25),rgba(7,17,29,.75))"></div>
    <div class="top"><span class="pill">${esc(s.tag)}</span>${ARROW}</div>
    <div class="glass" style="position:absolute;left:72px;right:72px;top:300px;padding:64px 56px;z-index:5">
      <h1 style="font-size:88px">${rich(s.headline)}</h1>
      ${s.body ? `<p class="body" style="margin-top:26px">${rich(s.body)}</p>` : ""}
      ${s.cta ? `<div style="margin-top:44px;display:inline-block;background:#F16241;color:#fff;border-radius:999px;padding:22px 40px;font:600 34px 'Sora'">${rich(s.cta)}</div>` : ""}
    </div>
    <div class="foot"><img class="logo" src="${LOGO_WHITE}"><span>ECOMSHUB.COM</span></div>`,
};

function slideHTML(s, src, i, n) {
  const fn = LAYOUTS[s.layout] || LAYOUTS.hero;
  return `<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@200;300;400;600&family=Manrope:wght@400;500;600&display=swap">
<style>${BASE}</style></head><body>${fn(s, src, i, n)}</body></html>`;
}

function overlayHTML(sc, last) {
  return `<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@200;300;400;600&family=Manrope:wght@400;500;600&display=swap">
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:Manrope;color:#E9F6F8}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,17,29,.55) 0%,rgba(7,17,29,0) 22%,rgba(7,17,29,0) 40%,rgba(7,17,29,.78) 66%,rgba(7,17,29,.92) 100%)}
.top{position:absolute;top:110px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center}
.pill{border:2px solid #E9F6F8;border-radius:999px;padding:12px 30px;font:500 28px Sora;letter-spacing:.16em;text-transform:uppercase;background:rgba(7,17,29,.25)}
.arrow{width:54px;height:54px}
.txt{position:absolute;left:80px;right:80px;bottom:${last ? 520 : 420}px}
h1{font:300 112px/1.02 Sora;text-transform:uppercase;letter-spacing:-.01em;text-shadow:0 4px 30px rgba(0,0,0,.35)}
h1 b{font-weight:400;color:#F16241}
p{font:500 42px/1.35 Manrope;margin-top:30px;opacity:.95}
.logo{position:absolute;left:80px;bottom:360px;height:110px}
</style></head><body><div class="shade"></div>
<div class="top"><span class="pill">${esc(sc.tag || "")}</span>${ARROW.replace('stroke="currentColor"', 'stroke="#E9F6F8"')}</div>
<div class="txt"><h1>${rich(sc.headline)}</h1>${sc.body ? `<p>${rich(sc.body)}</p>` : ""}</div>
${last ? `<img class="logo" src="${LOGO_WHITE}">` : ""}
</body></html>`;
}

async function main() {
  const specPath = resolve(process.argv[2]);
  const specDir = dirname(specPath);
  const spec = JSON.parse(readFileSync(specPath, "utf8"));
  const dir = join(OUT, spec.id);
  mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch();
  const outputs = [];

  if (spec.slides?.length) {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    for (const [i, s] of spec.slides.entries()) {
      await page.setContent(slideHTML(s, photoSrc(s.photo, specDir), i, spec.slides.length), { waitUntil: "networkidle" });
      await page.evaluate(() => document.fonts.ready);
      const file = join(dir, `slide-${String(i + 1).padStart(2, "0")}.jpg`);
      await page.screenshot({ path: file, type: "jpeg", quality: 90 });
      outputs.push(file);
    }
    await page.close();
  }

  if (spec.reel?.scenes?.length) {
    const tmp = join(dir, "tmp"); rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp);
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    const parts = [];
    const scenes = spec.reel.scenes;
    for (const [i, sc] of scenes.entries()) {
      await page.setContent(overlayHTML(sc, i === scenes.length - 1), { waitUntil: "networkidle" });
      await page.evaluate(() => document.fonts.ready);
      const png = join(tmp, `ov${i}.png`);
      await page.screenshot({ path: png, omitBackground: true });
      const clip = isAbsolute(sc.clip) ? sc.clip : resolve(specDir, sc.clip);
      const part = join(tmp, `s${i}.mp4`);
      const d = sc.seconds;
      // grade the clip, slow push-in, then fade the text overlay in
      const vf = `[0:v]scale=1188:2112:force_original_aspect_ratio=increase,crop=1188:2112,` +
        `scale=w='1188-108*t/${d}':h='2112-192*t/${d}':eval=frame,crop=1080:1920,` +
        `eq=saturation=0.82:contrast=1.06:brightness=-0.03,fps=30,format=yuv420p[bg];` +
        `[1:v]format=rgba,fade=in:st=0.25:d=0.5:alpha=1[ov];[bg][ov]overlay=0:0:shortest=1,format=yuv420p[v]`;
      execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-ss", String(sc.start ?? 1), "-t", String(d), "-i", clip,
        "-loop", "1", "-t", String(d), "-i", png, "-filter_complex", vf, "-map", "[v]", "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", part]);
      parts.push({ file: part, d });
    }
    await page.close();
    // join scenes with short cross-fades
    const X = 0.35;
    const inputs = parts.flatMap(p => ["-i", p.file]);
    let chain = "", last = "[0:v]", offset = 0;
    for (let i = 1; i < parts.length; i++) {
      offset += parts[i - 1].d - X;
      const outLbl = i === parts.length - 1 ? "[v]" : `[x${i}]`;
      chain += `${last}[${i}:v]xfade=transition=fade:duration=${X}:offset=${offset.toFixed(2)}${outLbl};`;
      last = outLbl;
    }
    const mp4 = join(dir, "reel.mp4");
    const args = ["-y", "-loglevel", "error", ...inputs, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"];
    if (parts.length > 1) args.push("-filter_complex", chain.replace(/;$/, ""), "-map", "[v]");
    else args.push("-map", "0:v");
    args.push("-map", `${parts.length}:a`, "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high",
      "-b:v", "4.5M", "-maxrate", "5M", "-bufsize", "8M", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", mp4);
    execFileSync("ffmpeg", args);
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-ss", "1.5", "-i", mp4, "-frames:v", "1", "-q:v", "3", join(dir, "cover.jpg")]);
    rmSync(tmp, { recursive: true, force: true });
    outputs.push(mp4, join(dir, "cover.jpg"));
  }

  await browser.close();
  console.log(JSON.stringify({ id: spec.id, outputs: outputs.map(p => p.slice(ROOT.length + 1)) }, null, 2));
}

main().catch(e => { console.error(e.stderr?.toString() || e); process.exit(1); });
