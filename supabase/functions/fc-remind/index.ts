// fc-remind: gửi thông báo nhắc nộp FC (web push). Không nhận nội dung từ bên ngoài: ai cần nhắc và câu chữ đều do database quyết định,
// mỗi máy × loại nhắc × hạn chỉ gửi 1 lần, nên gọi thừa cũng không gửi lại. {test: true} + phiên đăng nhập: gửi thử tới chính các máy của người đó.
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";
const APP = "https://cvrm-hcm.github.io/fc-cvrm/";
const cors = { "Access-Control-Allow-Origin": "https://cvrm-hcm.github.io", "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const out = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...cors, "Content-Type": "application/json" } });
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
type Sub = { endpoint: string; p256dh: string; auth: string };
async function keys() {
  let { data, error } = await db.rpc("push_srv_keys"); if (error) throw error;
  if (!data?.length) { const k = webpush.generateVAPIDKeys(); ({ data, error } = await db.rpc("push_srv_keys", { p_pub: k.publicKey, p_priv: k.privateKey })); if (error) throw error; }
  return data![0] as { pub: string; priv: string };
}
async function send(s: Sub, msg: { title: string; body: string; tag: string }, k: { pub: string; priv: string }) {
  try {
    const d = webpush.generateRequestDetails({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, JSON.stringify(msg), { TTL: 3 * 3600, urgency: "high", vapidDetails: { subject: APP, publicKey: k.pub, privateKey: k.priv } });
    const r = await fetch(d.endpoint, { method: "POST", headers: d.headers as Record<string, string>, body: d.body, signal: AbortSignal.timeout(10000) });
    if (r.status === 404 || r.status === 410) await db.rpc("push_srv_gone", { p_endpoint: s.endpoint });
    if (!r.ok) console.warn("push", r.status, new URL(s.endpoint).host, (await r.text()).slice(0, 200)); return r.status;
  } catch (e) { console.warn("push", new URL(s.endpoint).host, String(e).slice(0, 200)); return 0; }
}
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return out({ error: "method" }, 405);
  try {
    const b = await req.json().catch(() => ({})), k = await keys();
    if (b?.test === true) {
      const t = (req.headers.get("authorization") || "").replace(/^Bearer /i, ""); const { data } = await db.auth.getUser(t); const em = data?.user?.email; if (!em) return out({ error: "auth" }, 401);
      const { data: l, error } = await db.rpc("push_srv_mine", { p_email: em }); if (error) throw error;
      const st = await Promise.all((l || []).map((s: Sub) => send(s, { title: "Nhắc FC đã bật", body: "Máy này sẽ được nhắc khi bạn chưa nộp FC trước hạn.", tag: "test" }, k)));
      return out({ n: st.length, ok: st.filter((x) => x >= 200 && x < 300).length });
    }
    const { data: l, error } = await db.rpc("push_srv_claim"); if (error) throw error;
    const st = await Promise.all((l || []).map(async (s: Sub & { title: string; body: string; kind: string; due: string }) => { const r = await send(s, { title: s.title, body: s.body, tag: s.kind[0] === "w" ? "fc-week" : "fc-next" }, k); if (r === 0 || r === 429 || r >= 500) await db.rpc("push_srv_unclaim", { p_endpoint: s.endpoint, p_kind: s.kind, p_due: s.due }); return r; }));
    return out({ n: st.length, ok: st.filter((x) => x >= 200 && x < 300).length });
  } catch (e) { console.error(String((e as Error)?.message || e)); return out({ error: "server" }, 500); }
});
