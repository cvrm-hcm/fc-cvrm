-- Bản 24 (app 4.44): lịch sử FC chốt 17:00 ngày hạn FC tuần (fc_wk_hist) + job tự chạy mỗi ngày 17:00 giờ VN
-- Số chốt lấy từ fc_snap (FC theo MR × brand, luôn là số hiện tại vì app ghi lại sau mỗi lần sửa).

create table if not exists public.fc_wk_hist (
  period   text not null,
  team     text not null,
  day      date not null,              -- ngày hạn FC tuần (giờ VN), chốt lúc 17:00
  rep_name text not null,
  brand    text not null,
  fcv numeric, tgt numeric, act_qtd numeric, n_rows int, n_filled int,
  snap_at  timestamptz,                -- giờ fc_snap được ghi lần cuối trước khi chốt
  src      text,                       -- null = chốt 17:00; 'rebuild' = dựng lại từ lịch sử sửa FC (tuần trước khi có bảng này)
  at       timestamptz not null default now(),
  primary key (period, team, day, rep_name, brand)
);
alter table public.fc_wk_hist enable row level security;
drop policy if exists "scoped read" on public.fc_wk_hist;
create policy "scoped read" on public.fc_wk_hist for select
  using ((select is_reviewer()) or rep_name = (select my_rep()) or rep_name in (select cfo_reps()));
drop policy if exists "admin write" on public.fc_wk_hist;
create policy "admin write" on public.fc_wk_hist for all
  using ((select is_admin())) with check ((select is_admin()));

-- Chốt số: team nào có hạn FC tuần hôm nay (giờ VN) thì copy fc_snap của team đó. p_team / p_day để chạy tay.
create or replace function public.fc_wk_close(p_team text default null, p_day date default null)
returns int language plpgsql security definer set search_path = public as $$
declare d date := coalesce(p_day, (now() at time zone 'Asia/Ho_Chi_Minh')::date); n int := 0;
begin
  if auth.uid() is not null and not is_admin() then raise exception 'not allowed'; end if;
  insert into fc_wk_hist(period, team, day, rep_name, brand, fcv, tgt, act_qtd, n_rows, n_filled, snap_at, src)
  select s.period, s.team, d, s.rep_name, s.brand, s.fcv, s.tgt, s.act_qtd, s.n_rows, s.n_filled, s.at, null
  from fc_snap s join teams t on t.team = s.team
  where s.period = current_period()
    and (p_team is null or t.team = p_team)
    and (p_team is not null or coalesce(nullif(t.wk_dow, 0), case t.team when 'WHC' then 1 else 2 end) = extract(isodow from d))
    and (t.wk_from is null or d >= t.wk_from::date)
  on conflict (period, team, day, rep_name, brand) do update
    set fcv = excluded.fcv, tgt = excluded.tgt, act_qtd = excluded.act_qtd, n_rows = excluded.n_rows, n_filled = excluded.n_filled,
        snap_at = excluded.snap_at, src = null, at = now();
  get diagnostics n = row_count; return n;
end $$;
revoke all on function public.fc_wk_close(text, date) from public, anon;
grant execute on function public.fc_wk_close(text, date) to authenticated;

create extension if not exists pg_cron;
select cron.unschedule(jobid) from cron.job where jobname = 'fc_wk_close';
select cron.schedule('fc_wk_close', '0 10 * * *', $$select public.fc_wk_close()$$);   -- 10:00 UTC = 17:00 giờ VN

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 24 $$;

notify pgrst, 'reload schema';
select public.app_db_version() as db_version;
