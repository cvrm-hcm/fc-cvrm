// admin-reset-pw: admin cấp lại mật khẩu tạm cho 1 thành viên. Tự kiểm phiên đăng nhập và vai trò ADMIN trong team_members ở mỗi lần gọi.
// Không đổi được tài khoản ADMIN. Không ghi mật khẩu hay email vào log. Người được cấp lại phải đặt mật khẩu mới ở lần đăng nhập kế tiếp.
import { createClient } from "npm:@supabase/supabase-js@2";
const cors = { "Access-Control-Allow-Origin": "https://cvrm-hcm.github.io", "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const out = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...cors, "Content-Type": "application/json" } });
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false, autoRefreshToken: false } });
const lc = (x: unknown) => String(x ?? "").trim().toLowerCase();
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return out({ error: "method" }, 405);
  try {
    const t = (req.headers.get("authorization") || "").replace(/^Bearer /i, "");
    const { data: me } = t ? await db.auth.getUser(t) : { data: null }; const by = lc(me?.user?.email); if (!by) return out({ error: "auth" }, 401);
    const { data: mem, error } = await db.from("team_members").select("email, rep_name, role"); if (error) throw error;
    const who = mem!.find((m) => lc(m.email) === by); if (who?.role !== "ADMIN") return out({ error: "forbidden" }, 403);
    const b = await req.json().catch(() => ({})), email = lc(b?.email), pw = b?.password;
    if (!email || typeof pw !== "string" || pw.length < 8 || new TextEncoder().encode(pw).length > 72) return out({ error: "password" }, 400);
    const m = mem!.find((x) => lc(x.email) === email); if (!m) return out({ error: "member" }, 404);
    if (m.role === "ADMIN") return out({ error: "admin" }, 403);
    let id = "";
    for (let page = 1; page <= 10 && !id; page++) {
      const { data, error } = await db.auth.admin.listUsers({ page, perPage: 200 }); if (error) throw error;
      id = data.users.find((u) => lc(u.email) === email)?.id || ""; if (data.users.length < 200) break;
    }
    if (!id) return out({ error: "account" }, 404);
    const { error: e2 } = await db.auth.admin.updateUserById(id, { password: pw, user_metadata: { pw_changed: false } });
    if (e2) { console.warn("reset", e2.code || e2.status); return out({ error: e2.code === "weak_password" ? "weak" : "server" }, e2.code === "weak_password" ? 400 : 500); }
    console.log(`reset-pw: ${m.rep_name} bởi ${who.rep_name}`);
    return out({ ok: true });
  } catch (e) { console.error("reset-pw", String((e as Error)?.message || e).slice(0, 200)); return out({ error: "server" }, 500); }
});
