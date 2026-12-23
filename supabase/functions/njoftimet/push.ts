// Web Push pa varësi të jashtme: RFC 8291 (enkriptimi aes128gcm) dhe RFC 8292 (VAPID, ES256)
const te = new TextEncoder();
export const b64u = (b: ArrayBuffer | Uint8Array) => { let s = ""; for (const x of new Uint8Array(b as ArrayBuffer)) s += String.fromCharCode(x); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); };
export const unb64u = (s: string) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const bashko = (...a: Uint8Array[]) => { const o = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };
async function hkdf(salt: Uint8Array, ikm: Uint8Array, info: Uint8Array, n: number) {
  const k = await crypto.subtle.importKey("raw", ikm, "HKDF", false, ["deriveBits"]);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt, info }, k, n * 8));
}
/** Enkripton tekstin për një pajisje. `prove` përdoret vetëm nga testi me vektorin e RFC 8291. */
export async function enkripto(tekst: string, p256dh: string, auth: string, prove?: { salt: Uint8Array; cift: CryptoKeyPair }) {
  const ua = unb64u(p256dh), salt = prove?.salt ?? crypto.getRandomValues(new Uint8Array(16));
  const cift = prove?.cift ?? await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]) as CryptoKeyPair;
  const as = new Uint8Array(await crypto.subtle.exportKey("raw", cift.publicKey));
  const uaK = await crypto.subtle.importKey("raw", ua, { name: "ECDH", namedCurve: "P-256" }, false, []);
  const ecdh = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: uaK }, cift.privateKey, 256));
  const ikm = await hkdf(unb64u(auth), ecdh, bashko(te.encode("WebPush: info\0"), ua, as), 32);
  const cek = await hkdf(salt, ikm, te.encode("Content-Encoding: aes128gcm\0"), 16), nonce = await hkdf(salt, ikm, te.encode("Content-Encoding: nonce\0"), 12);
  const k = await crypto.subtle.importKey("raw", cek, "AES-GCM", false, ["encrypt"]);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: nonce }, k, bashko(te.encode(tekst), new Uint8Array([2]))));
  return bashko(salt, new Uint8Array([0, 0, 16, 0, as.length]), as, ct);
}
export async function vapid(endpoint: string, priv: JsonWebKey, pub: string, sub: string) {
  const k = await crypto.subtle.importKey("jwk", priv, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  const j = (o: unknown) => b64u(te.encode(JSON.stringify(o)));
  const t = j({ typ: "JWT", alg: "ES256" }) + "." + j({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub });
  return `vapid t=${t}.${b64u(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, k, te.encode(t)))}, k=${pub}`;
}
/** Vetëm shërbimet zyrtare të njoftimeve; asnjë adresë tjetër nuk thirret kurrë nga serveri. */
export function lejohet(e: string) {
  try { const u = new URL(e); return u.protocol === "https:" && !u.port && !u.username && /^(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|web\.push\.apple\.com|[a-z0-9-]+\.notify\.windows\.com)$/.test(u.hostname); } catch { return false; }
}
