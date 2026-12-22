-- Bản 32 (22/12/2026): thêm kênh "Pharmacy around" (segment = 'pa') cho nhà thuốc quanh BV, New launch
alter table public.mapping drop constraint if exists mapping_segment_check;
alter table public.mapping add constraint mapping_segment_check check (segment is null or segment = any (array['gov','priv','clinic','pa']));
do $do$ declare s text; n int;
begin
  -- Tra cứu: mã đã gán Pharmacy around thì trả về 'pa', không lấy type theo raw
  s := pg_get_functiondef('public.find_account(text)'::regprocedure);
  n := (length(s) - length(replace(s, 'max(x.segment) segment', ''))) / length('max(x.segment) segment');
  if n <> 1 or position('max(m.segment)' in s) = 0 then raise exception 'find_account khác bản 31'; end if;
  s := replace(s, 'max(x.segment) segment', $$case when bool_or(x.segment = 'pa') then 'pa' else max(x.segment) end segment$$);
  s := replace(s, 'max(m.segment)', $$case when bool_or(m.segment = 'pa') then 'pa' else max(m.segment) end$$);
  execute s;
end $do$;
-- Pharmacy around phải đăng ký trước với Commex: MR không add new, không đổi type, không xoá; danh sách chỉ đổi qua file địa bàn do Admin import
create or replace function public.guard_pa() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if public.my_email() <> '' and not public.is_admin() then
    if (tg_op = 'INSERT' and (new.segment = 'pa' or (public.is_launch_sku(new.sku) and exists (select 1 from public.mapping m where m.cust_code = new.cust_code and m.team = new.team and m.segment = 'pa'))))
      or (tg_op = 'UPDATE' and (coalesce(new.segment, '') = 'pa' or coalesce(old.segment, '') = 'pa') and (new.segment is distinct from old.segment or new.cust_code is distinct from old.cust_code))
      or (tg_op = 'DELETE' and old.segment = 'pa') then
      raise exception 'Pharmacy around phải đăng ký trước với Commex, chỉ dùng danh sách trong file địa bàn.';
    end if;
  end if;
  if tg_op = 'DELETE' then return old; end if; return new;
end $$;
revoke all on function public.guard_pa() from public, anon, authenticated;
drop trigger if exists trg_guard_pa on public.mapping;
create trigger trg_guard_pa before insert or update or delete on public.mapping for each row execute function public.guard_pa();
create or replace function public.app_db_version() returns integer language sql immutable set search_path to '' as $$ select 32 $$;
