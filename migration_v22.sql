-- Bản 22 (app 4.37): listing New launch — BV core + MR tự thêm BV, MR cập nhật BV trong Territory của mình.
alter table public.listing add column if not exists alias text;                            -- tên ngắn hiển thị (VD BV Từ Dũ)
alter table public.listing add column if not exists core boolean not null default false;   -- BV core của plan; false = MR tự thêm
alter table public.listing add column if not exists added_by text;

-- merge code thuộc Territory của MR đang đăng nhập (mọi team, mọi SKU)
create or replace function public.my_mcs() returns setof text
  language sql stable security definer set search_path = public as $$
  select distinct coalesce(cm.merge_code, m.cust_code) from mapping m left join cust_merge cm on cm.cust_code = m.cust_code
  where m.rep_name = my_rep() and m.status in ('active', 'proposed')
$$;

drop policy if exists "mr read own" on public.listing;
create policy "mr read own" on public.listing for select to authenticated using (mc in (select public.my_mcs()));
drop policy if exists "mr update own" on public.listing;
create policy "mr update own" on public.listing for update to authenticated using (mc in (select public.my_mcs())) with check (mc in (select public.my_mcs()));
drop policy if exists "mr add" on public.listing;
create policy "mr add" on public.listing for insert to authenticated with check (mc in (select public.my_mcs()) and not core);
drop policy if exists "mr remove own add" on public.listing;
create policy "mr remove own add" on public.listing for delete to authenticated using (not core and added_by = (select public.my_email()));
drop policy if exists "reviewer read" on public.listing_log;
create policy "reviewer read" on public.listing_log for select to authenticated using ((select public.is_reviewer()) or mc in (select public.my_mcs()));

create or replace function public.listing_track() returns trigger
  language plpgsql security definer set search_path = public as $$
declare f text; o text; n text;
begin
  new.updated_at := now(); new.updated_by := my_email();
  if tg_op = 'INSERT' then new.added_by := coalesce(new.added_by, my_email()); end if;
  if my_email() <> '' and not is_reviewer() then   -- MR: chỉ đổi trạng thái, ngày dự kiến, ghi chú
    if tg_op = 'INSERT' then new.core := false; new.priority := null; new.added_by := my_email();
    else new.core := old.core; new.priority := old.priority; new.alias := old.alias; new.added_by := old.added_by; end if;
  end if;
  foreach f in array array['priority', 'st_ntbv', 'st_kd', 'exp_ntbv', 'exp_kd'] loop
    n := to_jsonb(new) ->> f;
    o := case when tg_op = 'UPDATE' then to_jsonb(old) ->> f else null end;
    if n is distinct from o and not (tg_op = 'INSERT' and n is null) then
      insert into listing_log (product, mc, field, old_v, new_v, by_email) values (new.product, new.mc, f, o, n, my_email());
    end if;
  end loop;
  return new;
end $$;

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 22 $$;

notify pgrst, 'reload schema';

select public.app_db_version() as db_version;
