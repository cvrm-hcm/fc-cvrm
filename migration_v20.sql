-- Bản 20 (app 4.34): số FC theo brand (fc_snap) cập nhật khi MR sửa dòng Địa bàn chung của đồng nghiệp.
-- Trước đây MR chỉ ghi được fc_snap của chính mình → CFO / RFFM xem số cũ của MR kia.
-- fc_snap_bump: cộng chênh lệch FC (VND) vào fc_snap của MR cùng địa bàn, chỉ khi MR đó thật sự chung account × SKU với người sửa.

create or replace function public.fc_snap_bump(p_period text, p_rep text, p_brand text, p_delta numeric)
  returns int language plpgsql security definer set search_path = public as $$
declare n int;
begin
  if p_delta is null or p_delta = 0 then return 0; end if;
  if p_period is distinct from current_period() then raise exception 'period'; end if;
  if not (is_admin() or is_reviewer() or p_rep = my_rep() or p_rep in (select my_co_reps())) then raise exception 'not allowed'; end if;
  update fc_snap set fcv = greatest(0, round(coalesce(fcv, 0) + p_delta)), at = now(), by_email = my_email()
    where period = p_period and rep_name = p_rep and brand = p_brand;
  get diagnostics n = row_count; return n;
end $$;
revoke all on function public.fc_snap_bump(text, text, text, numeric) from public, anon;
grant execute on function public.fc_snap_bump(text, text, text, numeric) to authenticated;

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 20 $$;

notify pgrst, 'reload schema';

select public.app_db_version() as db_version;
