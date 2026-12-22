-- Bản 30 (22/12/2026): mã phòng khám tự add gõ SĐT có số 0 đầu → đổi về đúng mã trong raw (không số 0) để khớp sales; FC giữ nguyên
create or replace function public.fix_phone_codes() returns jsonb language plpgsql security definer set search_path to 'public' as $$
declare r jsonb;
begin
  if my_email() <> '' and not public.is_admin() then raise exception 'Chỉ admin'; end if;
  with u as (
    update mapping m set cust_code = ltrim(m.cust_code, '0')
    where m.cust_code ~ '^0[0-9]{8,10}$'
      and (exists (select 1 from customers c where c.cust_code = ltrim(m.cust_code, '0')) or exists (select 1 from mapping x where x.cust_code = ltrim(m.cust_code, '0')))
      and not exists (select 1 from mapping x where x.rep_name = m.rep_name and x.cust_code = ltrim(m.cust_code, '0') and x.sku = m.sku)
    returning m.cust_code, m.cust_name, m.rep_name)
  select coalesce(jsonb_agg(distinct jsonb_build_object('code', cust_code, 'name', cust_name, 'rep', rep_name)), '[]'::jsonb) into r from u;
  return r;
end $$;
revoke all on function public.fix_phone_codes() from public, anon;
grant execute on function public.fix_phone_codes() to authenticated, service_role;
-- Hàm chỉ dành cho người đã đăng nhập
revoke execute on function public.fc_period_ok(text), public.listing_track(), public.my_mcs(), public.next_period(), public.stamp_poa(), public.stamp_tender_upcoming() from public, anon;
grant execute on function public.fc_period_ok(text), public.my_mcs(), public.next_period(), public.listing_track(), public.stamp_poa(), public.stamp_tender_upcoming() to authenticated, service_role;
create or replace function public.app_db_version() returns integer language sql immutable set search_path to '' as $$ select 30 $$;

-- 30.1: tự sao lưu mỗi đêm 23:30 (giờ VN); schema bak không mở ra API
create schema if not exists bak;
revoke all on schema bak from public, anon, authenticated;
create table if not exists bak.daily (day date not null, tbl text not null, n int not null, data jsonb not null, at timestamptz not null default now(), primary key (day, tbl));
alter table bak.daily enable row level security;
create or replace function bak.run() returns void language plpgsql security definer set search_path to '' as $$
declare t text; d date := (now() at time zone 'Asia/Ho_Chi_Minh')::date;
begin
  foreach t in array array['fc_entries', 'mapping', 'submissions', 'targets', 'prices', 'cust_merge', 'listing', 'settings', 'teams', 'poa_inputs', 'tender_upcoming'] loop
    execute format('insert into bak.daily(day, tbl, n, data) select $1, %L, count(*), coalesce(jsonb_agg(to_jsonb(x)), ''[]''::jsonb) from public.%I x on conflict (day, tbl) do update set n = excluded.n, data = excluded.data, at = now()', t, t) using d;
  end loop;
end $$;
revoke all on function bak.run() from public, anon, authenticated;
select cron.schedule('daily-backup', '30 16 * * *', 'select bak.run()');
