// Ndërton kopjen publike të faqes: vetëm skedarët që i duhen shfletuesit, me JS dhe CSS të minifikuar.
// Burimi i lexueshëm mbetet në depo; publikohet vetëm dalja. Përdorimi: node publiko.mjs <dalja>
import { transform } from "esbuild";
import { promises as fs } from "fs";
import path from "path";
import { createHash } from "crypto";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "../..");
const OUT = path.resolve(process.argv[2] || path.join(ROOT, "_publike"));
const SHENIMI = "<!-- © 2026 Pasqyra e Kosovës. Të gjitha të drejtat e rezervuara. Ndalohet kopjimi i kodit, dizajnit dhe metodologjisë pa leje me shkrim. -->";

// Çka publikohet. Gjithçka tjetër (motor/, debug/, docs/, site/ndertimi/, .github/) mbetet private.
const PERFSHIHEN = ["index.html", "robots.txt", "sitemap.xml", "LICENSE", "site", "data"];
const PERJASHTOHEN = [/^site\/ndertimi(\/|$)/, /(^|\/)__pycache__(\/|$)/, /\.py$/, /\.md$/];

async function kopjo(rel) {
  const src = path.join(ROOT, rel);
  let st;
  try { st = await fs.stat(src); } catch { return; }
  if (PERJASHTOHEN.some((r) => r.test(rel))) return;
  if (st.isDirectory()) {
    for (const f of await fs.readdir(src)) await kopjo(path.posix.join(rel, f));
    return;
  }
  const dst = path.join(OUT, rel);
  await fs.mkdir(path.dirname(dst), { recursive: true });
  if (rel.endsWith(".html")) await fs.writeFile(dst, await minifiko(await fs.readFile(src, "utf8"), rel));
  else if (rel.endsWith(".js")) await fs.writeFile(dst, SHENIMI.replace("<!--", "/*").replace("-->", "*/") + "\n" + (await js(await fs.readFile(src, "utf8"), rel)));
  else await fs.copyFile(src, dst);
}

async function js(code, ku) {
  // Pa "format": esbuild nuk i riemërton emrat e nivelit të lartë, që skriptet e ndryshme të faqes t'i shohin njëri-tjetrin.
  const r = await transform(code, { loader: "js", minify: true, legalComments: "none", charset: "utf8", target: "es2019", logLevel: "silent" });
  if (r.warnings.length) console.log(`  ${ku}: ${r.warnings.length} paralajmërime nga esbuild`);
  return r.code.trim();
}

async function css(code) {
  const r = await transform(code, { loader: "css", minify: true, legalComments: "none", charset: "utf8", logLevel: "silent" });
  return r.code.trim();
}

async function minifiko(html, ku) {
  const pjeset = [];
  const re = /<(script|style)(\s[^>]*)?>([\s\S]*?)<\/\1>/gi;
  let m, fundi = 0, nJs = 0, nCss = 0;
  while ((m = re.exec(html))) {
    const [gjithe, etiketa, atr = "", brenda] = m;
    pjeset.push(html.slice(fundi, m.index));
    fundi = m.index + gjithe.length;
    const tipi = (atr.match(/type\s*=\s*["']?([^"'\s>]+)/i) || [])[1] || "";
    if (etiketa.toLowerCase() === "script" && !/\ssrc\s*=/i.test(atr) && brenda.trim() && (!tipi || /javascript|module/i.test(tipi))) {
      pjeset.push(`<script${atr}>${await js(brenda, ku)}</script>`); nJs++;
    } else if (etiketa.toLowerCase() === "style" && brenda.trim()) {
      pjeset.push(`<style${atr}>${await css(brenda)}</style>`); nCss++;
    } else pjeset.push(gjithe);
  }
  pjeset.push(html.slice(fundi));
  let dal = pjeset.join("")
    .replace(/<!--(?!\s*©)[\s\S]*?-->/g, "")   // komentet HTML hiqen, shënimi © mbetet
    .replace(/\n\s*\n+/g, "\n");
  // Vulat CSP rillogariten, sepse minifikimi e ndryshon kodin (shih motor/csp.py)
  const vula = [...dal.matchAll(/<script((?:\s[^>]*)?)>([\s\S]*?)<\/script>/gi)].filter((x) => !/\ssrc\s*=|ld\+json/i.test(x[1])).map((x) => `'sha256-${createHash("sha256").update(x[2], "utf8").digest("base64")}'`);
  dal = dal.replace(/script-src 'self'[^;"]*/, () => "script-src 'self' " + [...new Set(vula)].join(" "));
  if (!dal.includes("Të gjitha të drejtat e rezervuara")) dal = dal.replace(/^(<!doctype html>)?/i, (d) => (d || "") + SHENIMI);
  console.log(`  ${ku}: ${nJs} skripte, ${nCss} stile, ${Math.round(html.length / 1024)} → ${Math.round(dal.length / 1024)} KB`);
  return dal;
}

await fs.rm(OUT, { recursive: true, force: true });
await fs.mkdir(OUT, { recursive: true });
for (const p of PERFSHIHEN) await kopjo(p);
await fs.writeFile(path.join(OUT, ".nojekyll"), "");
console.log("Gati:", OUT);
