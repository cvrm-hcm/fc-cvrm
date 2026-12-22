-- Bản 29 (22/12/2026): Tra cứu địa bàn tìm theo mọi tên của 1 mã, viết tắt, SĐT có / không số 0; chỉ account TPHCM
create table if not exists public.account_dir (
  cust_code text primary key, names text[] not null default '{}', city text, district text, src text, updated_at timestamptz not null default now());
alter table public.account_dir enable row level security;
drop policy if exists "member read" on public.account_dir; create policy "member read" on public.account_dir for select to authenticated using ((select public.is_member()));
drop policy if exists "admin write" on public.account_dir; create policy "admin write" on public.account_dir for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));

-- Chuẩn hoá tên để tìm: bỏ dấu, đổi viết tắt (BV, PK, PM, NT, ĐK, QT, ĐHYD…), bỏ học vị
create or replace function public.acc_norm(s text) returns text language sql immutable parallel safe set search_path to 'public' as $$
  select btrim(regexp_replace(regexp_replace(regexp_replace(coalesce(string_agg(
    case t when 'bv' then 'benh vien' when 'bvdk' then 'benh vien da khoa' when 'bvqt' then 'benh vien quoc te' when 'pk' then 'phong kham' when 'pkdk' then 'phong kham da khoa' when 'pm' then 'phong kham'
      when 'nt' then 'nha thuoc' when 'ntbv' then 'nha thuoc benh vien' when 'dk' then 'da khoa' when 'qt' then 'quoc te' when 'dh' then 'dai hoc' when 'dhyd' then 'dai hoc y duoc' when 'umc' then 'dai hoc y duoc'
      when 'tt' then 'trung tam' when 'ttyt' then 'trung tam y te' when 'nd' then 'nhan dan' when 'ndgd' then 'nhan dan gia dinh' when 'cs' then 'co so' when 'spk' then 'san phu khoa' when 'ps' then 'phu san'
      when 'tp' then 'thanh pho' when 'hcm' then 'ho chi minh' when 'tphcm' then 'thanh pho ho chi minh'
      when 'bs' then '' when 'ts' then '' when 'ths' then '' when 'cki' then '' when 'ckii' then '' when 'ck' then '' when 'dr' then '' else t end, ' ' order by i), ''),
    '\mq ?([0-9]+)\M', 'quan \1', 'g'), '\mphong mach\M', 'phong kham', 'g'), '(\mbac si\M|\s)+', ' ', 'g'))
  from unnest(string_to_array(btrim(regexp_replace(public.vn_fold(s), '[^a-z0-9]+', ' ', 'g')), ' ')) with ordinality u(t, i) $$;
-- SĐT / mã: bỏ 84 và số 0 đầu (raw lưu 903456789, MR gõ 0903 456 789)
create or replace function public.code_key(s text) returns text language sql immutable parallel safe set search_path to '' as $$
  select case when d ~ '^84[0-9]{9,10}$' then substr(d, 3) else ltrim(d, '0') end from (select regexp_replace(coalesce(s, ''), '[^0-9]', '', 'g') d) x $$;
create or replace function public.is_hcm(c text) returns boolean language sql immutable parallel safe set search_path to 'public' as $$
  select public.acc_norm(c) in ('ho chi minh', 'thanh pho ho chi minh', 'sai gon') $$;

-- Admin nạp raw: lưu mọi tên từng thấy của mã (mới nhất đứng đầu) + tỉnh thành, quận
create or replace function public.dir_upsert(rows jsonb) returns integer language plpgsql security definer set search_path to 'public' as $$
declare n int;
begin
  if not public.is_admin() then raise exception 'Chỉ admin'; end if;
  insert into account_dir as a (cust_code, names, city, district, src, updated_at)
  select r->>'cust_code', array(select jsonb_array_elements_text(r->'names')), nullif(r->>'city', ''), nullif(r->>'district', ''), 'raw', now()
  from jsonb_array_elements(rows) r where coalesce(r->>'cust_code', '') <> ''
  on conflict (cust_code) do update set
    names = (select coalesce(array_agg(x order by o), '{}') from (select x, min(o) o from unnest(excluded.names || a.names) with ordinality u(x, o) where btrim(x) <> '' group by x order by 2 limit 10) z),
    city = coalesce(excluded.city, a.city), district = coalesce(excluded.district, a.district), src = 'raw', updated_at = now();
  get diagnostics n = row_count; return n;
end $$;

drop function if exists public.find_account(text);
create function public.find_account(q text)
returns table(cust_code text, cust_name text, address text, segment text, in_raw boolean, merge_code text, merge_name text, reps jsonb, alt text[], district text, city_known boolean)
language plpgsql stable security definer set search_path to 'public' as $$
declare t text := btrim(coalesce(q, '')); d text; f text; ws text[];
begin
  if not public.is_member() or length(t) < 2 then return; end if;
  d := public.code_key(t); f := public.acc_norm(t); ws := string_to_array(nullif(f, ''), ' ');
  if t ~ '[[:alpha:]]' or length(regexp_replace(t, '[^0-9]', '', 'g')) < 4 then d := ''; end if;   -- tên có số (BV 115, Quận 11): không coi là SĐT
  return query
  with cand as (
    select c.cust_code, c.cust_name, c.address, c.segment, true in_raw, false mapped from customers c
    union all select m.cust_code, max(m.cust_name), max(m.address), max(m.segment), false, true from mapping m group by m.cust_code
    union all select a.cust_code, max(a.cust_name), null, null, false, false from accounts_seen a group by a.cust_code
    union all select x.cust_code, x.names[1], null, null, false, false from account_dir x
  ), acc as (
    select x.cust_code, (array_agg(x.cust_name order by x.in_raw desc) filter (where coalesce(x.cust_name, '') <> ''))[1] cust_name, array_agg(distinct x.cust_name) filter (where coalesce(x.cust_name, '') <> '') ns,
      max(x.address) address, max(x.segment) segment, bool_or(x.in_raw) in_raw, bool_or(x.mapped) mapped
    from cand x group by x.cust_code
  ), al as (select l.mc, string_agg(distinct l.alias, ' ') a from listing l where coalesce(l.alias, '') <> '' group by l.mc
  ), full_ as (
    select a.cust_code, coalesce(x.names[1], a.cust_name) nm, a.address, a.segment, a.in_raw, a.ns || coalesce(x.names, '{}') ns, x.district, a.mapped, (x.city is not null or a.mapped) ck, cm.merge_code mc, cm.merge_name mn,
      ' ' || public.acc_norm(array_to_string(a.ns || coalesce(x.names, '{}'), ' ') || ' ' || coalesce(cm.merge_name, '') || ' ' || coalesce(al.a, '')) hay
    from acc a left join account_dir x on x.cust_code = a.cust_code left join cust_merge cm on cm.cust_code = a.cust_code left join al on al.mc = coalesce(cm.merge_code, a.cust_code)
    where a.mapped or x.city is null or public.is_hcm(x.city)      -- chỉ TPHCM; mã trong địa bàn team hoặc chưa rõ tỉnh vẫn hiện
  ), hit as (
    select h.*, case when lower(h.cust_code) = lower(t) or (length(d) >= 5 and public.code_key(h.cust_code) = d) then 0 when length(d) >= 3 and public.code_key(h.cust_code) like d || '%' then 1
      when f <> '' and position(' ' || f || ' ' in h.hay || ' ') > 0 then 2 else 3 end score
    from full_ h
    where lower(h.cust_code) = lower(t) or (length(d) >= 3 and public.code_key(h.cust_code) like d || '%')
       or (length(f) >= 2 and not exists (select 1 from unnest(ws) w where w <> '' and position(' ' || w || case when w ~ '^[0-9]{1,3}$' then ' ' else '' end in h.hay || ' ') = 0))
    order by score, h.mapped desc, h.in_raw desc, h.nm limit 30
  )
  select h.cust_code, h.nm, h.address, h.segment, h.in_raw, h.mc, h.mn,
    (select coalesce(jsonb_agg(jsonb_build_object('rep', r.rep_name, 'team', r.team, 'n', r.n, 'brands', r.brands, 'self', r.self,
        'prop', r.prop, 'direct', r.direct, 'by', coalesce(tm.rep_name, r.by_email), 'at', r.at) order by r.direct desc, r.rep_name), '[]'::jsonb)
     from (select m.rep_name, max(m.team) as team, count(*) as n, string_agg(distinct m.brand, ', ') as brands, bool_or(m.self_add) as self,
             bool_and(m.status = 'proposed') as prop, bool_or(m.cust_code = h.cust_code) as direct, max(m.added_by) as by_email, max(m.added_at) as at
           from public.mapping m
           where (m.cust_code = h.cust_code or m.cust_code = coalesce(h.mc, h.cust_code)
                  or m.cust_code in (select c2.cust_code from public.cust_merge c2 where c2.merge_code = coalesce(h.mc, h.cust_code)))
             and (m.ratio > 0 or m.status = 'proposed')
           group by m.rep_name) r
     left join public.team_members tm on lower(tm.email) = lower(r.by_email)),
    (select array_agg(distinct n) from unnest(h.ns) n where public.acc_norm(n) <> public.acc_norm(h.nm)), h.district, h.ck
  from hit h order by h.score, h.mapped desc, h.in_raw desc, h.nm;
end $$;
revoke all on function public.find_account(text), public.dir_upsert(jsonb) from public, anon;
grant execute on function public.find_account(text), public.dir_upsert(jsonb) to authenticated, service_role;
create or replace function public.app_db_version() returns integer language sql immutable set search_path to '' as $$ select 29 $$;
