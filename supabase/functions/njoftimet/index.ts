// Njoftimet në telefon (Web Push). Veprimet:
//  prove  – pajisja e regjistruar kërkon një njoftim prove për veten
//  dergo  – orari i bazës (pg_cron, me çelësin e brendshëm): lexon data/njoftimet.json nga depoja publike dhe dërgon vetëm të rejat
//  nis    – (çelësi i brendshëm) krijon çiftin VAPID një herë; pjesa private mbetet vetëm në bazë
import { b64u, enkripto, lejohet, vapid } from "./push.ts";
const URLB = Deno.env.get("SUPABASE_URL")!, KEY = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
const FAQJA = "https://arberbehluliks-dotcom.github.io/kosova-arkivi/site/index.html", TE_REJAT = "https://raw.githubusercontent.com/arberbehluliks-dotcom/kosova-arkivi/main/data/njoftimet.json";
const CORS = { "Access-Control-Allow-Origin": "https://arberbehluliks-dotcom.github.io", "Access-Control-Allow-Headers": "authorization, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS", "Vary": "Origin" };
const pgj = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });
async function db(rruga: string, o: RequestInit = {}) {
  const r = await fetch(`${URLB}/rest/v1/${rruga}`, { ...o, headers: { apikey: KEY, Authorization: `Bearer ${KEY}`, "Content-Type": "application/json", ...(o.headers || {}) } });
  if (!r.ok) throw new Error("baza " + r.status); const t = await r.text(); return t ? JSON.parse(t) : null;
}
const cfg = async () => Object.fromEntries((await db("push_cfg?select=k,v")).map((x: { k: string; v: unknown }) => [x.k, x.v]));
type Paj = { id: string; endpoint: string; p256dh: string; auth: string; temat: string[] };
async function dergo(p: Paj, c: Record<string, any>, m: unknown) {
  if (!lejohet(p.endpoint)) { await db(`push_pajisjet?id=eq.${p.id}`, { method: "DELETE" }); return "hequr"; }
  // Çelës i pavlefshëm (regjistrim i rremë): hiqet, që të mos përpunohet çdo herë
  let trupi: Uint8Array; try { trupi = await enkripto(JSON.stringify(m), p.p256dh, p.auth); } catch { await db(`push_pajisjet?id=eq.${p.id}`, { method: "DELETE" }); return "hequr"; }
  try {
    const r = await fetch(p.endpoint, { method: "POST", redirect: "error", signal: AbortSignal.timeout(10000), headers: { Authorization: await vapid(p.endpoint, c.vapid_priv, c.vapid_pub, FAQJA), "Content-Encoding": "aes128gcm", "Content-Type": "application/octet-stream", TTL: "86400", Urgency: "normal" }, body: trupi });
    await r.body?.cancel();
    if (r.status === 404 || r.status === 410) { await db(`push_pajisjet?id=eq.${p.id}`, { method: "DELETE" }); return "hequr"; }
    return r.ok ? "ok" : "gabim " + r.status;
  } catch { return "gabim lidhje"; }
}
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  if (req.method !== "POST") return pgj({ gabim: "metoda" }, 405);
  let b: any = {}; try { b = JSON.parse((await req.text()).slice(0, 5000)); } catch { return pgj({ gabim: "json" }, 400); }
  try {
    if (b.veprimi === "prove") {
      if (typeof b.e !== "string" || !lejohet(b.e)) return pgj({ gabim: "adresa" }, 400);
      const p = await db("rpc/push_prove", { method: "POST", body: JSON.stringify({ e: b.e }) });
      if (!p?.length) return pgj({ ok: false, arsyeja: "prit" });
      const r = await dergo(p[0], await cfg(), { t: "✅ Njoftimet janë ndezur", b: "Do të të lajmërojmë vetëm kur ndryshon diçka që ti ndjek.", u: "#m-fav", g: "prove" });
      return pgj({ ok: r === "ok", arsyeja: r });
    }
    const c = await cfg(), h = req.headers.get("x-celesi") || "";
    if (!c.cron || h.length !== c.cron.length || h !== c.cron) return pgj({ gabim: "nuk lejohet" }, 403);
    if (b.veprimi === "nis") {
      if (c.vapid_pub) return pgj({ ok: true, ekziston: true });
      const k = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]) as CryptoKeyPair;
      const pub = b64u(await crypto.subtle.exportKey("raw", k.publicKey)), priv = await crypto.subtle.exportKey("jwk", k.privateKey);
      await db("push_cfg", { method: "POST", body: JSON.stringify([{ k: "vapid_priv", v: { kty: priv.kty, crv: priv.crv, x: priv.x, y: priv.y, d: priv.d } }, { k: "vapid_pub", v: pub }]) });
      return pgj({ ok: true, pub });
    }
    if (b.veprimi === "dergo") {
      const f = await fetch(TE_REJAT + "?t=" + Date.now(), { signal: AbortSignal.timeout(15000) }); if (!f.ok) throw new Error("njoftimet.json " + f.status);
      const kufi = new Date(Date.now() - 3 * 864e5).toISOString().slice(0, 10);
      const L = ((await f.json()).ndryshimet || []).filter((x: any) => x && /^[a-z0-9-]{6,40}$/.test(x.id) && typeof x.k === "string" && x.d >= kufi).slice(0, 300);
      // Shënohen të dërguara para dërgimit: më mirë një njoftim i humbur sesa i përsëritur
      const reja = L.length ? await db("push_derguar?on_conflict=id", { method: "POST", headers: { Prefer: "resolution=ignore-duplicates,return=representation" }, body: JSON.stringify(L.map((x: any) => ({ id: x.id }))) }) : [];
      const ids = new Set(reja.map((x: any) => x.id)), N = L.filter((x: any) => ids.has(x.id)), nr: Record<string, number> = {};
      if (N.length) for (let fundit = ""; ;) { // sipas id-së, jo offset: fshirjet gjatë rrugës nuk kapërcejnë askënd
        const P: Paj[] = await db(`push_pajisjet?select=id,endpoint,p256dh,auth,temat&order=id&limit=500${fundit && `&id=gt.${fundit}`}`);
        const pune = P.map((p) => ({ p, m: N.filter((x: any) => p.temat.includes(x.k)) })).filter((x) => x.m.length);
        for (let j = 0; j < pune.length; j += 25) for (const r of await Promise.all(pune.slice(j, j + 25).map(({ p, m }) => dergo(p, c, m.length === 1 ? { t: String(m[0].t).slice(0, 120), b: String(m[0].b).slice(0, 300), u: "#m-fav", g: m[0].k } : { t: `🔔 ${m.length} ndryshime te të ndjekurat`, b: m.slice(0, 4).map((x: any) => x.t).join(" · ").slice(0, 300), u: "#m-fav", g: "permbledhje" })))) nr[r] = (nr[r] || 0) + 1;
        if (P.length < 500) break; fundit = P[P.length - 1].id;
      }
      await db("push_log", { method: "POST", body: JSON.stringify({ te_reja: N.length, rezultati: nr }) });
      return pgj({ ok: true, te_reja: N.length, nr });
    }
    return pgj({ gabim: "veprimi" }, 400);
  } catch (e) { console.error(String(e)); return pgj({ gabim: "serveri" }, 500); }
});
