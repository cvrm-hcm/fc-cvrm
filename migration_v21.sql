-- Bản 21 (app 4.37): tracking listing New launch (Firialta, Qlaira) theo BV × kênh (NTBV, Khoa Dược).
-- Chỉ lưu merge code + trạng thái; tên BV, MR phụ trách lấy từ Territory hiện tại trên app.
-- Admin / RFFM đọc và cập nhật. Mỗi lần đổi trạng thái / ngày dự kiến ghi vào listing_log. (MR + BV core: migration_v22.sql)

create table if not exists public.listing (
  product    text not null,                 -- brand new launch: FIRIALTA, QLAIRA
  mc         text not null,                 -- merge code (account Bayer)
  priority   text,                          -- Must win / Priority 1 / Priority 2
  st_ntbv    text,                          -- trạng thái Nhà thuốc BV
  st_kd      text,                          -- trạng thái Khoa Dược
  exp_ntbv   date,                          -- ngày listing dự kiến NTBV
  exp_kd     date,                          -- ngày listing dự kiến Khoa Dược
  note       text,
  updated_at timestamptz not null default now(),
  updated_by text,
  primary key (product, mc)
);

create table if not exists public.listing_log (
  id       bigserial primary key,
  product  text not null,
  mc       text not null,
  field    text not null,
  old_v    text,
  new_v    text,
  at       timestamptz not null default now(),
  by_email text
);
create index if not exists listing_log_k on public.listing_log (product, mc, at desc);

alter table public.listing enable row level security;
alter table public.listing_log enable row level security;
drop policy if exists "reviewer all" on public.listing;
create policy "reviewer all" on public.listing for all to authenticated
  using ((select public.is_reviewer())) with check ((select public.is_reviewer()));
drop policy if exists "reviewer read" on public.listing_log;
create policy "reviewer read" on public.listing_log for select to authenticated using ((select public.is_reviewer()));

create or replace function public.listing_track() returns trigger
  language plpgsql security definer set search_path = public as $$
declare f text; o text; n text;
begin
  new.updated_at := now(); new.updated_by := my_email();
  foreach f in array array['priority', 'st_ntbv', 'st_kd', 'exp_ntbv', 'exp_kd'] loop
    n := to_jsonb(new) ->> f;
    o := case when tg_op = 'UPDATE' then to_jsonb(old) ->> f else null end;
    if n is distinct from o and not (tg_op = 'INSERT' and n is null) then
      insert into listing_log (product, mc, field, old_v, new_v, by_email) values (new.product, new.mc, f, o, n, my_email());
    end if;
  end loop;
  return new;
end $$;
drop trigger if exists listing_track on public.listing;
create trigger listing_track before insert or update on public.listing for each row execute function public.listing_track();

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 21 $$;

notify pgrst, 'reload schema';

select public.app_db_version() as db_version;
