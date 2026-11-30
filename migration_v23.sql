-- Bản 23 (app 4.39): First order New launch (KPI ≥ 5 box).
-- sales_agg: ngày + số box của đơn đầu trong tháng (tính khi nạp raw). listing: first order dự kiến MR điền khi chưa có đơn.
alter table public.sales_agg add column if not exists first_date date;
alter table public.sales_agg add column if not exists first_qty numeric;
alter table public.listing add column if not exists fo_date date;
alter table public.listing add column if not exists fo_box numeric;

create or replace function public.listing_track() returns trigger
  language plpgsql security definer set search_path = public as $$
declare f text; o text; n text;
begin
  new.updated_at := now(); new.updated_by := my_email();
  if tg_op = 'INSERT' then new.added_by := coalesce(new.added_by, my_email()); end if;
  if my_email() <> '' and not is_reviewer() then   -- MR: chỉ đổi trạng thái, ngày dự kiến, first order dự kiến, ghi chú
    if tg_op = 'INSERT' then new.core := false; new.priority := null; new.added_by := my_email();
    else new.core := old.core; new.priority := old.priority; new.alias := old.alias; new.added_by := old.added_by; end if;
  end if;
  foreach f in array array['priority', 'st_ntbv', 'st_kd', 'exp_ntbv', 'exp_kd', 'fo_date', 'fo_box'] loop
    n := to_jsonb(new) ->> f;
    o := case when tg_op = 'UPDATE' then to_jsonb(old) ->> f else null end;
    if n is distinct from o and not (tg_op = 'INSERT' and n is null) then
      insert into listing_log (product, mc, field, old_v, new_v, by_email) values (new.product, new.mc, f, o, n, my_email());
    end if;
  end loop;
  return new;
end $$;

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 23 $$;

notify pgrst, 'reload schema';

select public.app_db_version() as db_version;
