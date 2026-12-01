-- Bản 26 (app 4.49): FC quý sau. Admin mở FC quý sau (settings.next_open) → MR nhập / submit, RFFM duyệt cho quý sau song song quý hiện tại.
-- Số lưu theo period của quý sau, nên khi admin chuyển kỳ sang quý mới, số đã nhập giữ nguyên để sửa tiếp.
alter table public.settings add column if not exists next_open boolean not null default false;
alter table public.settings add column if not exists next_deadline date;

create or replace function public.next_period() returns text
  language sql stable security definer set search_path = public as
$$ select case when quarter >= 4 then (year + 1)::text || 'Q1' else year::text || 'Q' || (quarter + 1)::text end from settings where id = 1 $$;

-- Kỳ MR được ghi: quý hiện tại khi chưa khoá, hoặc quý sau khi admin đã mở
create or replace function public.fc_period_ok(p text) returns boolean
  language sql stable security definer set search_path = public as
$$ select (p = current_period() and period_open()) or (p = next_period() and coalesce((select next_open from settings where id = 1), false)) $$;

drop policy if exists "mr insert own fc" on public.fc_entries;
create policy "mr insert own fc" on public.fc_entries for insert
  with check (fc_period_ok(period) and not rep_approved(period) and mapping_id in (select m.id from mapping m where m.rep_name = (select my_rep())));
drop policy if exists "mr update own fc" on public.fc_entries;
create policy "mr update own fc" on public.fc_entries for update
  using (mapping_id in (select m.id from mapping m where m.rep_name = (select my_rep())))
  with check (fc_period_ok(period) and not rep_approved(period) and mapping_id in (select m.id from mapping m where m.rep_name = (select my_rep())));
drop policy if exists "mr insert shared fc" on public.fc_entries;
create policy "mr insert shared fc" on public.fc_entries for insert
  with check (fc_period_ok(period) and mapping_id in (select my_shared_ids()) and not mapping_rep_approved(mapping_id, period));
drop policy if exists "mr update shared fc" on public.fc_entries;
create policy "mr update shared fc" on public.fc_entries for update
  using (mapping_id in (select my_shared_ids()))
  with check (fc_period_ok(period) and mapping_id in (select my_shared_ids()) and not mapping_rep_approved(mapping_id, period));

drop policy if exists "mr submit own" on public.submissions;
create policy "mr submit own" on public.submissions for insert
  with check (rep_name = my_rep() and fc_period_ok(period) and status = 'submitted');
drop policy if exists "mr resubmit own" on public.submissions;
create policy "mr resubmit own" on public.submissions for update
  using (rep_name = my_rep() and status <> 'approved')
  with check (rep_name = my_rep() and fc_period_ok(period) and status = 'submitted');

create or replace function public.app_db_version() returns int
  language sql immutable set search_path = '' as $$ select 26 $$;

notify pgrst, 'reload schema';
select public.app_db_version() as db_version;
