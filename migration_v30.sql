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
