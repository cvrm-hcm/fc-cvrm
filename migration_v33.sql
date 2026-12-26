-- Bản 33 (27/12/2026): nhắc nộp FC bằng thông báo trên điện thoại / máy tính (web push). Chỉ gửi cho máy đã tự bật nhắc.
create extension if not exists pg_net with schema extensions;
create schema if not exists push;
revoke all on schema push from public, anon, authenticated;
create table if not exists push.keys (id int primary key default 1 check (id = 1), pub text not null, priv text not null, at timestamptz not null default now());
create table if not exists push.subs (endpoint text primary key, email text not null, p256dh text not null, auth text not null, ua text, at timestamptz not null default now());
create index if not exists push_subs_email on push.subs (email);
create table if not exists push.log (email text not null, endpoint text not null, kind text not null, due text not null, at timestamptz not null default now(), primary key (endpoint, kind, due));
revoke all on all tables in schema push from public, anon, authenticated;

create or replace function public.push_key() returns text language sql stable security definer set search_path to '' as $$
  select k.pub from push.keys k where k.id = 1 and public.is_member() $$;
create or replace function public.push_save(p_endpoint text, p_p256dh text, p_auth text, p_ua text default null) returns void language plpgsql security definer set search_path to '' as $$
begin
  if not public.is_member() then raise exception 'Không có quyền'; end if;
  if p_endpoint !~ '^https://[a-z0-9.-]+\.(googleapis\.com|push\.apple\.com|mozilla\.com|windows\.com)/' or length(p_endpoint) > 1000 or length(p_p256dh) > 200 or length(p_auth) > 100 then raise exception 'Thiết bị không hỗ trợ'; end if;
  if (select count(*) from push.subs s where s.email = public.my_email()) >= 10 then delete from push.subs s where s.endpoint in (select x.endpoint from push.subs x where x.email = public.my_email() order by x.at limit 1); end if;
  insert into push.subs (endpoint, email, p256dh, auth, ua) values (p_endpoint, public.my_email(), p_p256dh, p_auth, left(p_ua, 200))
    on conflict (endpoint) do update set email = excluded.email, p256dh = excluded.p256dh, auth = excluded.auth, ua = excluded.ua, at = now();
end $$;
create or replace function public.push_remove(p_endpoint text) returns void language sql security definer set search_path to '' as $$
  delete from push.subs s where s.endpoint = p_endpoint and s.email = public.my_email() $$;
create or replace function public.push_has(p_endpoint text) returns boolean language sql stable security definer set search_path to '' as $$
  select exists (select 1 from push.subs s where s.endpoint = p_endpoint and s.email = public.my_email()) $$;

-- Chỉ server (service_role) gọi được các hàm dưới
create or replace function public.push_srv_keys(p_pub text default null, p_priv text default null) returns table (pub text, priv text) language plpgsql security definer set search_path to '' as $$
begin
  if p_pub is not null and p_priv is not null then insert into push.keys (id, pub, priv) values (1, p_pub, p_priv) on conflict (id) do nothing; end if;
  return query select k.pub, k.priv from push.keys k where k.id = 1;
end $$;
create or replace function public.push_srv_mine(p_email text) returns table (endpoint text, p256dh text, auth text) language sql stable security definer set search_path to '' as $$
  select s.endpoint, s.p256dh, s.auth from push.subs s where s.email = lower(p_email) $$;
create or replace function public.push_srv_gone(p_endpoint text) returns void language sql security definer set search_path to '' as $$
  delete from push.subs s where s.endpoint = p_endpoint $$;
-- Ai cần nhắc lúc p_now: FC tuần (24 giờ và 3 giờ trước hạn) và FC quý sau (ngày trước hạn, ngày hạn). Chỉ 8:00–20:00 giờ VN.
create or replace function public.push_srv_due(p_now timestamptz default now()) returns table (email text, endpoint text, p256dh text, auth text, kind text, due text, title text, body text) language sql stable security definer set search_path to '' as $$
  with n as (select p_now at time zone 'Asia/Ho_Chi_Minh' vn), st as (select s.*, public.current_period() pk, public.next_period() npk from public.settings s where s.id = 1),
  ppl as (select lower(m.email) email, m.rep_name, coalesce(nullif(m.team, 'ALL'), (select x.team from public.mapping x where x.rep_name = m.rep_name and x.status = 'active' group by x.team order by count(*) desc limit 1)) team
    from public.team_members m where exists (select 1 from public.mapping x where x.rep_name = m.rep_name and x.status = 'active')),
  tw as (select t.team, t.wk_time, t.wk_dow, (select min(d.d) from (select ((n.vn::date + g) + t.wk_time::time) d from n, generate_series(0, 7) g) d, n where extract(isodow from d.d) = t.wk_dow and d.d > n.vn) due from public.teams t where t.wk_dow between 1 and 7 and t.wk_time ~ '^\d{2}:\d{2}$'),
  wk as (select p.email, case when tw.due - n.vn <= interval '3 hours' then 'w3' else 'w24' end kind, to_char(tw.due, 'YYYY-MM-DD') due, 'Bạn chưa nộp FC tuần' title,
      'Hạn ' || tw.wk_time || case when tw.due::date = n.vn::date then ' hôm nay' else ' ngày mai' end || '. Mở app, xem lại số rồi bấm Submit.' body
    from ppl p join tw on tw.team = p.team cross join n cross join st
    where not coalesce(st.locked, false) and tw.due - n.vn <= interval '24 hours'
      and not exists (select 1 from public.submit_log l where l.rep_name = p.rep_name and l.status = 'submitted' and l.period <= st.pk and (l.at at time zone 'Asia/Ho_Chi_Minh') > tw.due - interval '6 days')),
  nq as (select p.email, case when st.next_deadline = n.vn::date then 'q0' else 'q1' end kind, to_char(st.next_deadline, 'YYYY-MM-DD') due, 'Bạn chưa nộp FC ' || substr(st.npk, 5) || '''' || substr(st.npk, 3, 2) title,
      'Hạn ' || case when st.next_deadline = n.vn::date then 'hôm nay' else 'ngày mai' end || ' (' || to_char(st.next_deadline, 'DD/MM') || '). Mở app, chọn quý sau để nhập và Submit.' body
    from ppl p cross join n cross join st
    where st.next_open and st.next_deadline is not null and st.next_deadline - n.vn::date between 0 and 1 and extract(hour from n.vn) >= 9
      and not exists (select 1 from public.submissions s where s.rep_name = p.rep_name and s.period = st.npk and s.status in ('submitted', 'approved')))
  select s.email, s.endpoint, s.p256dh, s.auth, a.kind, a.due, a.title, a.body from (select * from wk union all select * from nq) a join push.subs s on s.email = a.email cross join n
  where extract(hour from n.vn) >= 8 and extract(hour from n.vn) < 20 $$;
-- Gửi lỗi tạm thời (mạng, máy chủ thông báo bận): trả lại để lượt sau gửi tiếp
create or replace function public.push_srv_unclaim(p_endpoint text, p_kind text, p_due text) returns void language sql security definer set search_path to '' as $$
  delete from push.log l where l.endpoint = p_endpoint and l.kind = p_kind and l.due = p_due $$;
revoke all on function public.push_srv_unclaim(text, text, text) from public, anon, authenticated;
grant execute on function public.push_srv_unclaim(text, text, text) to service_role;
-- Nhận việc rồi mới gửi: mỗi máy × loại nhắc × hạn chỉ 1 lần, gọi trùng cũng không gửi lại
create or replace function public.push_srv_claim() returns table (email text, endpoint text, p256dh text, auth text, kind text, due text, title text, body text) language plpgsql security definer set search_path to '' as $$
#variable_conflict use_column
begin
  return query with d as (select * from public.push_srv_due(now())), i as (insert into push.log (email, endpoint, kind, due) select d.email, d.endpoint, d.kind, d.due from d on conflict do nothing returning push.log.endpoint, push.log.kind, push.log.due)
    select d.email, d.endpoint, d.p256dh, d.auth, d.kind, d.due, d.title, d.body from d join i on i.endpoint = d.endpoint and i.kind = d.kind and i.due = d.due;
  delete from push.log l where l.at < now() - interval '60 days';
end $$;
revoke all on function public.push_key(), public.push_save(text, text, text, text), public.push_remove(text), public.push_has(text) from public, anon;
grant execute on function public.push_key(), public.push_save(text, text, text, text), public.push_remove(text), public.push_has(text) to authenticated;
revoke all on function public.push_srv_keys(text, text), public.push_srv_mine(text), public.push_srv_gone(text), public.push_srv_due(timestamptz), public.push_srv_claim() from public, anon, authenticated;
grant execute on function public.push_srv_keys(text, text), public.push_srv_mine(text), public.push_srv_gone(text), public.push_srv_due(timestamptz), public.push_srv_claim() to service_role;
create or replace function public.app_db_version() returns integer language sql immutable set search_path to '' as $$ select 33 $$;
-- Lịch: 30 phút / lần, 8:00–19:30 giờ VN
select cron.schedule('fc_remind', '0,30 1-12 * * *', $$select net.http_post(url := 'https://qngmdcpkqwtvlroxsnim.supabase.co/functions/v1/fc-remind', body := '{}'::jsonb, timeout_milliseconds := 20000)$$);
