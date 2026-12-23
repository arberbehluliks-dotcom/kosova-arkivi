// Testi i enkriptimit me vektorin zyrtar të RFC 8291 (shtojca A) dhe i nënshkrimit VAPID: node --experimental-strip-types prova.mjs
import { b64u, enkripto, lejohet, unb64u, vapid } from "./push.ts";
const pub = "BP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A8", d = "yfWPiYE-n46HLnH0KqZOF1fJJU3MYrct3AELtAQ-oRw", R = unb64u(pub);
const jwk = { kty: "EC", crv: "P-256", x: b64u(R.slice(1, 33)), y: b64u(R.slice(33)) }, al = { name: "ECDH", namedCurve: "P-256" };
const cift = { publicKey: await crypto.subtle.importKey("jwk", jwk, al, true, []), privateKey: await crypto.subtle.importKey("jwk", { ...jwk, d }, al, true, ["deriveBits"]) };
const o = b64u(await enkripto("When I grow up, I want to be a watermelon", "BCVxsr7N_eNgVRqvHtD0zTZsEc6-VV-JvLexhqUzORcxaOzi6-AYWXvTBHm4bjyPjs7Vd8pZGH6SRpkNtoIAiw4", "BTBZMqHH6r4Tts7J_aSIgg", { salt: unb64u("DGv6ra1nlYgDCS1FRnbzlw"), cift }));
const prit = "DGv6ra1nlYgDCS1FRnbzlwAAEABBBP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A_yl95bQpu6cVPTpK4Mqgkf1CXztLVBSt2Ks3oZwbuwXPXLWyouBWLVWGNWQexSgSxsj_Qulcy4a-fN";
let g = 0; const p = (k, t) => { if (!k) { g++; console.log("GABIM:", t); } };
p(o === prit, "vektori i RFC 8291 nuk përputhet");
const k = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]), h = await vapid("https://fcm.googleapis.com/fcm/send/x", await crypto.subtle.exportKey("jwk", k.privateKey), "PUB", "https://a.b");
const [, t] = h.match(/^vapid t=([^,]+), k=PUB$/) || [, "a.b.c"], [a, b, c] = t.split(".");
p(await crypto.subtle.verify({ name: "ECDSA", hash: "SHA-256" }, k.publicKey, unb64u(c), new TextEncoder().encode(a + "." + b)), "nënshkrimi VAPID"); p(JSON.parse(atob(b)).aud === "https://fcm.googleapis.com", "aud");
for (const e of ["https://fcm.googleapis.com/x", "https://web.push.apple.com/x", "https://updates.push.services.mozilla.com/x", "https://db5p.notify.windows.com/x"]) p(lejohet(e), e);
for (const e of ["http://fcm.googleapis.com/x", "https://169.254.169.254/x", "https://fcm.googleapis.com.keq.com/", "https://a@fcm.googleapis.com/", "https://fcm.googleapis.com:8443/", "file:///etc", "x"]) p(!lejohet(e), "lejohet " + e);
console.log(`Njoftimet, enkriptimi: ${g} gabime`); process.exit(g ? 1 : 0);
